# Cartigo - Shopping Cart

A full-stack shopping cart web application built with **React**, **FastAPI**, and **PostgreSQL**. The project is completely containerized using Docker, making it easy to run and develop.

## Tech Stack

### Frontend
- **Framework**: React.js
- **HTTP Client**: Axios
- **Build Tool**: Create React App (react-scripts)

### Backend
- **Framework**: FastAPI (Python)
- **Database ORM**: SQLAlchemy
- **Data Validation**: Pydantic
- **Server**: Uvicorn

### Database
- **Engine**: PostgreSQL 16

### Infrastructure
- **Containerization**: Docker & Docker Compose

## Prerequisites
- Docker and Docker Compose installed on your system.

## Getting Started

To get the project up and running locally, follow these steps:

1. Clone the repository and navigate to the project root directory:
```bash
cd Shopping-Cart
```

2. Start the application using Docker Compose:
```bash
docker-compose up --build
```

This will spin up three containers:
- **db**: PostgreSQL database running on port `5432`
- **backend**: FastAPI server running on port `8000` (http://localhost:8000)
- **frontend**: React application running on port `3000` (http://localhost:3000)

## API Endpoints

The backend provides a RESTful API to manage products. When the database is initialized, it comes pre-seeded with some sample products (e.g., phone, laptop).

- `GET /` - Health check / Greeting
- `GET /products` - Retrieve all products
- `GET /product/{id}` - Retrieve a specific product by its ID
- `POST /products` - Add a new product
- `PUT /products/{id}` - Update an existing product
- `DELETE /products/{id}` - Delete a product

## Development

- **Frontend proxy**: The React app is configured to proxy API requests to `http://localhost:8000` during development.
- **Database Configuration**: The database is initialized automatically with tables based on the SQLAlchemy models on backend startup.