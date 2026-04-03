from flask import Blueprint, request, jsonify
from app.models import db, Book
from sqlalchemy import or_

books_bp = Blueprint('books', __name__, url_prefix='/api/books')

# ================ CREATE ================
@books_bp.route('', methods=['POST'])
def create_book():
    """Create a new book in the catalog."""
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Invalid JSON data'}), 400

    # Validate required fields
    required_fields = ['title', 'author', 'genre', 'publicationYear']
    if not data:
        return jsonify({'error': 'Request body is required'}), 400

    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400

    try:
        pub_year = int(data['publicationYear'])
        if pub_year < 0 or pub_year > 2100:
            return jsonify({'error': 'publicationYear must be between 0 and 2100'}), 400
    except (ValueError, TypeError):
        return jsonify({'error': 'publicationYear must be an integer'}), 400

    # Create new book
    book = Book(
        title = data['title'],
        author = data['author'],
        genre = data['genre'],
        publicationYear = pub_year,
        availability = data.get('availability', True)
    )

    try:
        db.session.add(book)
        db.session.commit()
        return jsonify(book.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to create book', 'details': str(e)}), 500

# ================= READ ALL OPTIONAL FILTERS ================
@books_bp.route('', methods=['GET'])
def get_books():
    """Get all books with optinal filtering by title, author, genre, or availability."""
    try:
        query = Book.query

        # Filter by title
        title = request.args.get('title')
        if title:
            query = query.filter(Book.title.ilike(f'%{title}%'))

        # Filter by author
        author = request.args.get('author')
        if author:
            query = query.filter(Book.author.ilike(f'%{author}%'))

        # Filter by genre
        genre = request.args.get('genre')
        if genre:
            query = query.filter(Book.genre.ilike(f'%{genre}%'))

        # Filter by availability
        availability = request.args.get('availability')
        if availability:
            avail_bool = availability.lower() in ['true', '1', 'yes']
            query = query.filter(Book.availability == avail_bool)

        # Pagination
        page = request.args.get('page', 1, type==int)
        per_page = request.args.get('perPage', 10, type=int)

        # Execute query with pagination
        paginated = query.paginate(page=page, per_page=per_page, error_out=False)

        return jsonify({
            'books': [book.to_dict() for book in paginated.items],
            'pagination': {
                'page': page,
                'perPage': per_page,
                'total': paginated.total,
                'pages': paginated.pages
            }
        }), 200
    except Exception as e:
        return jsonify({'error': 'Failed to retrieve books', 'details': str(e)}), 500

# ================= READ SINGLE ================
@books_bp.route('/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': f'Book with id {book_id} not found'}), 404
    return jsonify(book.to_dict()), 200

# ================== SEARCH ================
@books_bp.route('/search', methods=['GET'])
def search_books():
    """Search books by title or author using a single query parameter."""
    query_param = request.args.get('q')
    if not query_param:
        return jsonify({'error': 'Query parameter "q" is required'}), 400

    try:
        search_term = f'%{query_param}%'
        books = Book.query.filter(
            or_(
                Book.title.ilike(search_term),
                Book.author.ilike(search_term)
            )
        ).all()

        return jsonify({
            'query': query_param,
            'count': len(books),
            'books': [book.to_dict() for book in books]
        }), 200
    except Exception as e:
        return jsonify({'error': 'Search failed', 'details': str(e)}), 500

# ================= UPDATE ================
@books_bp.route('/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': f'Book with id {book_id} not found'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'error': 'Request body is required'}), 400

    try:
        # Update fields if provided
        if 'title' in data and data['title']:
            book.title = data['title'].strip()
        if 'author' in data and data['author']:
            book.author = data['author'].strip()
        if 'genre' in data and data['genre']:
            book.genre = data['genre'].strip()
        if 'publicationYear' in data and data['publicationYear']:
            pub_year = int(data['publicationYear'])
            if pub_year < 0 or pub_year > 2100:
                return jsonify({'error': 'publicationYear must be between 0 and 2100'}), 400
            book.publicationYear = pub_year
        if 'availability' in data:
            book.availability = bool(data['availability'])

        db.session.commit()
        return jsonify(book.to_dict()), 200
    except ValueError:
        return jsonify({'error': 'publicationYear must be an integer'}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to update book', 'details': str(e)}), 500

# ================= DELETE ================
@books_bp.route('/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': f'Book with id {book_id} not found'}), 404

    try:
        db.session.delete(book)
        db.session.commit()
        return jsonify({'message': f'Book with id {book_id} deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to delete book', 'details': str(e)}), 500

# ================== ERROR HANDLERS ================
@books_bp.errorhandler(404)
def bad_request(error):
    return jsonify({'error': 'Bad request', 'details': str(error)}), 400

@books_bp.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Resource not found'}), 404

@books_bp.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500