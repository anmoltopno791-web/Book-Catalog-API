import os
from flask import Flask, jsonify

# Root route
@app.route('/')
def home():
    """API home endpoint."""
    return jsonify({
        'message': 'Book Catalog API',
        'version': '1.0.0',
        'endpoint': {
            'POST /api/books': 'Create a new book',
            'GET /api/books': 'Get all books (with optional filters: title, author, genre, availability)',
            'GET /api/books/<id>': 'Get a single book by ID',
            'GET /api/books/search?p=<query>': 'Search books by title or author',
            'PUT /api/books/<id>': 'Update a book',
            'DELETE /api/books/<id>': 'Delete a book'
        }
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)