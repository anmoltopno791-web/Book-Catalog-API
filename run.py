import os
from flask import Flask, jsonify
from app.config import config
from app.models import db
from app.routes import books_bp

def create_app(config_name=None):
    """ Application factory function to create and configure the Flask app. """
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')

    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Initialize database
    db.init_app(app)

    # Register blueprints
    app.register_blueprint(books_bp)

    # Create database tables
    with app.app_context():
        db.create_all()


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

    # Health check endpoint
    @app.route('/health')
    def health():
        """Health check endpoint."""
        return jsonify({'status': 'healthy'}), 200

    # Global error handler
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Endpoint not found'}), 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        return jsonify({'error': 'Method not allowed'}), 405

    @app.errorhandler(500)
    def internal_server_error(error):
        return jsonify({'error': 'Internal server error'}), 500

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)