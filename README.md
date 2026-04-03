# Book Catalog API

A Flask-based REST API for managing a library's book catalog. Supports complete CRUD operations, advanced search, and filtering by multiple criteria.

## Features

- ✅ **CRUD Operations**: Create, Read (single/all), Update, Delete books
- ✅ **Advanced Search**: Search by title or author with partial matching
- ✅ **Filtering**: Filter by title, author, genre, and availability status
- ✅ **Pagination**: Built-in pagination support for large datasets
- ✅ **Error Handling**: Comprehensive error validation and responses
- ✅ **RESTful Design**: Proper HTTP status codes and response formats

## Book Attributes

Each book in the catalog contains:

- `id` (integer, auto-generated)
- `title` (string, required)
- `author` (string, required)
- `genre` (string, required)
- `publicationYear` (integer, required)
- `availability` (boolean, default: true)
- `createdAt` (datetime, auto-generated)
- `updatedAt` (datetime, auto-generated)

## Installation

### 1. Clone/Setup the Repository

```bash
cd Book_Catlog_API
```

### 2. Create a Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### 1. Create a Book

**POST** `/api/books`

Request body:

```json
{
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "genre": "Fiction",
  "publicationYear": 1925,
  "availability": true
}
```

Response (201 Created):

```json
{
  "id": 1,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "genre": "Fiction",
  "publicationYear": 1925,
  "availability": true,
  "createdAt": "2024-01-15T10:30:00",
  "updatedAt": "2024-01-15T10:30:00"
}
```

---

### 2. Get All Books

**GET** `/api/books`

Optional query parameters:

- `title` - Filter by title (partial match)
- `author` - Filter by author (partial match)
- `genre` - Filter by genre (partial match)
- `availability` - Filter by availability (true/false)
- `page` - Page number (default: 1)
- `perPage` - Items per page (default: 10, max: 100)

Examples:

```bash
# Get all books
GET /api/books

# Get first 5 books
GET /api/books?page=1&perPage=5

# Get available books by author
GET /api/books?author=Fitzgerald&availability=true

# Get books by genre
GET /api/books?genre=Fiction
```

Response (200 OK):

```json
{
  "books": [
    {
      "id": 1,
      "title": "The Great Gatsby",
      "author": "F. Scott Fitzgerald",
      "genre": "Fiction",
      "publicationYear": 1925,
      "availability": true,
      "createdAt": "2024-01-15T10:30:00",
      "updatedAt": "2024-01-15T10:30:00"
    }
  ],
  "pagination": {
    "page": 1,
    "perPage": 10,
    "total": 1,
    "pages": 1
  }
}
```

---

### 3. Get a Single Book

**GET** `/api/books/<id>`

Example:

```bash
GET /api/books/1
```

Response (200 OK):

```json
{
  "id": 1,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "genre": "Fiction",
  "publicationYear": 1925,
  "availability": true,
  "createdAt": "2024-01-15T10:30:00",
  "updatedAt": "2024-01-15T10:30:00"
}
```

Response (404 Not Found):

```json
{
  "error": "Book with id 999 not found"
}
```

---

### 4. Search Books

**GET** `/api/books/search?q=<query>`

Searches by title OR author (partial match).

Examples:

```bash
# Search for "Gatsby"
GET /api/books/search?q=Gatsby

# Search for author "Fitzgerald"
GET /api/books/search?q=Fitzgerald
```

Response (200 OK):

```json
{
  "query": "Gatsby",
  "count": 1,
  "books": [
    {
      "id": 1,
      "title": "The Great Gatsby",
      "author": "F. Scott Fitzgerald",
      "genre": "Fiction",
      "publicationYear": 1925,
      "availability": true,
      "createdAt": "2024-01-15T10:30:00",
      "updatedAt": "2024-01-15T10:30:00"
    }
  ]
}
```

---

### 5. Update a Book

**PUT** `/api/books/<id>`

Request body (partial update, only include fields to update):

```json
{
  "availability": false,
  "genre": "Classic Fiction"
}
```

Response (200 OK):

```json
{
  "id": 1,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "genre": "Classic Fiction",
  "publicationYear": 1925,
  "availability": false,
  "createdAt": "2024-01-15T10:30:00",
  "updatedAt": "2024-01-15T11:45:00"
}
```

---

### 6. Delete a Book

**DELETE** `/api/books/<id>`

Example:

```bash
DELETE /api/books/1
```

Response (200 OK):

```json
{
  "message": "Book with id 1 deleted successfully"
}
```

---

### Health Check

**GET** `/health`

Response (200 OK):

```json
{
  "status": "healthy"
}
```

## Error Responses

The API returns standard HTTP status codes:

| Status Code | Meaning                                       |
| ----------- | --------------------------------------------- |
| 200         | OK - Request successful                       |
| 201         | Created - Resource created                    |
| 400         | Bad Request - Invalid input or missing fields |
| 404         | Not Found - Resource doesn't exist            |
| 500         | Internal Server Error - Server error          |

Error response format:

```json
{
  "error": "Description of the error",
  "details": "Additional details if available"
}
```

## Example Usage with cURL

```bash
# Create a book
curl -X POST http://localhost:5000/api/books \
  -H "Content-Type: application/json" \
  -d '{
    "title": "To Kill a Mockingbird",
    "author": "Harper Lee",
    "genre": "Fiction",
    "publicationYear": 1960,
    "availability": true
  }'

# Get all books
curl http://localhost:5000/api/books

# Get books by author
curl "http://localhost:5000/api/books?author=Harper%20Lee"

# Search for a book
curl "http://localhost:5000/api/books/search?q=Mockingbird"

# Update a book
curl -X PUT http://localhost:5000/api/books/1 \
  -H "Content-Type: application/json" \
  -d '{"availability": false}'

# Delete a book
curl -X DELETE http://localhost:5000/api/books/1
```

## Database

By default, the application uses SQLite (`books.db`). To use PostgreSQL:

```bash
# Set environment variable
export DATABASE_URL="postgresql://username:password@localhost:5432/book_catalog"
# or on Windows:
# set DATABASE_URL=postgresql://username:password@localhost:5432/book_catalog
```

## Project Structure

```
Book_Catlog_API/
├── app.py                 # Flask app factory and main entry point
├── models.py             # Database models (Book)
├── routes.py             # API endpoints (CRUD, search)
├── config.py             # Configuration (dev, prod, test)
├── requirements.txt      # Python dependencies
├── books.db              # SQLite database (auto-created)
├── .github/
│   └── agents/
│       └── book-catalog-api-dev.agent.md  # Agent customization
└── README.md             # This file
```

## Environment Variables

Create a `.env` file to customize settings:

```env
FLASK_ENV=development
DATABASE_URL=sqlite:///books.db
```

## Testing

You can test the API using:

- **cURL** (shown above)
- **Postman** (import endpoints into a collection)
- **Python requests**:

  ```python
  import requests

  # Create a book
  response = requests.post('http://localhost:5000/api/books', json={
      'title': 'Test Book',
      'author': 'Test Author',
      'genre': 'Fiction',
      'publicationYear': 2024,
      'availability': True
  })
  print(response.json())
  ```

## Production Deployment

To deploy in production, use Gunicorn:

```bash
gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app()"
```

## License

Open source project - feel free to use and modify.

## Support

For issues or questions, refer to the endpoint documentation above or review the code in `routes.py`.
