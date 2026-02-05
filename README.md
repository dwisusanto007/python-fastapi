# Product API

A robust REST API for managing products, built with Python, FastAPI, and SQLAlchemy.

## Features
- Full CRUD operations for Products
- Pydantic Validation & Serialization
- SQLAlchemy ORM with SQLite
- Swagger UI Documentation
- Unit Tests with Pytest

## Setup & Installation

### Prerequisites
- Python 3.8+
- pip

### Installation
1. Clone the repository (if not already handled)
2. Create virtual environment:
    ```bash
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    ```
3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application
Start the development server:
```bash
uvicorn app.main:app --reload
```
The API will be available at `http://localhost:8000`.

## Documentation
- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Testing
Run unit tests with:
```bash
pytest
```

## API Structure
- `api/v1/products`: Product endpoints
    - `POST /`: Create product
    - `GET /`: List products
    - `GET /{id}`: Get product details
    - `PUT /{id}`: Update product
    - `DELETE /{id}`: Delete product
