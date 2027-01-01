# Basic Blog Flask API

A RESTful blog API built with Python and Flask. The project allows users to manage blog posts through API endpoints and includes interactive API documentation using Swagger UI.

## Features

- List all blog posts
- Create new posts
- Update existing posts
- Delete posts
- Search posts by title or content
- Sort posts by title or content
- API documentation with Swagger UI
- Frontend integration using JavaScript

## Technologies

- Python
- Flask
- Flask-CORS
- Flask-Swagger-UI
- JavaScript
- HTML and CSS
- Postman

## Installation

Install the required packages:

```bash
pip install flask flask-cors flask-swagger-ui
```

## Running the Backend

From the project root, run:

```bash
python3 backend/backend_app.py
```

The API runs on port `5002`.

## API Documentation

Open the Swagger UI documentation at:

```text
http://localhost:5002/api/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/posts` | Retrieve all posts |
| POST | `/api/posts` | Create a post |
| PUT | `/api/posts/{post_id}` | Update a post |
| DELETE | `/api/posts/{post_id}` | Delete a post |
| GET | `/api/posts/search` | Search posts |

The list endpoint also supports optional sorting by title or content.

## Frontend

The frontend is located in the `frontend` folder.

Run it locally with:

```bash
cd frontend
python frontend_app.py
```

Open `http://127.0.0.1:5001` in your browser and enter the backend API URL.

## Testing

API endpoints were tested using Postman.
