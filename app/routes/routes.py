from flask import Blueprint, request, jsonify
from models import db, Book
from sqlalchemy import or_

books_bp = Blueprint('books', __name__, url_prefix='api/books')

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