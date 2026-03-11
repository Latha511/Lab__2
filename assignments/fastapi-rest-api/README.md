# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn to build a RESTful API using FastAPI, including endpoints for CRUD operations, request validation, and OpenAPI documentation. Students will implement an API for a simple resource and test it with HTTP clients.

## 📝 Tasks

### 🛠️  Task 1: Set up FastAPI project

#### Description
Create a new FastAPI app with required dependencies and a running server.

#### Requirements
Completed project should:

- Install `fastapi` and `uvicorn` using pip
- Create an `app.py` module with a FastAPI instance
- Include a root endpoint (`GET /`) that returns a welcome message

### 🛠️  Task 2: Implement CRUD endpoints

#### Description
Add endpoints to manage a collection of `Book` resources in-memory.

#### Requirements
Completed API should:

- Define a Pydantic model `Book` with fields `id`, `title`, `author`, and `year`
- Include `GET /books`, `GET /books/{book_id}`, `POST /books`, `PUT /books/{book_id}`, `DELETE /books/{book_id}`
- Return proper status codes (200, 201, 404, 204) and error messages

### 🛠️  Task 3: Add validation and docs

#### Description
Validate incoming request data and verify OpenAPI docs.

#### Requirements
Completed program should:

- Use Pydantic validation for input payloads
- Reject invalid `year` values (e.g., year <= 0)
- Confirm `/docs` and `/redoc` auto-generated documentation is accessible

## 🧪 Bonus Task (Optional)

- Add query parameters for filtering books by author or year.
- Add persistent storage by saving to a local JSON file.

## 📁 Files

- `assignments/fastapi-rest-api/README.md`
- `assignments/fastapi-rest-api/starter-code.py`
