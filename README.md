[//]: # (# FastAPI + SQLAlchemy Sample Project)

A learning-focused sample application demonstrating REST API using FastAPI with SQLAlchemy ORM and MySQL database.

## Project Overview

This project showcases a complete CRUD application with user management and item tracking features. It's designed as a hands-on example to learn key concepts including:

- **FastAPI** framework for building modern APIs
- **SQLAlchemy 2.0** ORM for database operations
- **MySQL 8.4** as the relational database
- **Pydantic** for data validation and serialization
- **Alembic** for database migrations
- **Docker Compose** for containerized development environment

## Features

- User registration with secure password hashing (bcrypt)
- CRUD operations for users and items
- One-to-many relationship (User → Items)
- Database connection pooling and health checks
- Automatic API documentation (Swagger UI)
- Environment-based configuration
- Database schema auto-creation on startup

## Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy 2.0** - SQL toolkit and ORM
- **Pydantic** - Data validation using Python type annotations
- **MySQL 8.4** - Relational database
- **PyMySQL** - Pure Python MySQL driver
- **Bcrypt** - Password hashing
- **Uvicorn** - ASGI server
- **Docker & Docker Compose** - Containerization

## Project Structure

```
.
├── main.py            # FastAPI application and route definitions
├── models.py          # SQLAlchemy database models
├── schemas.py         # Pydantic schemas for request/response validation
├── crud.py            # Database operations (Create, Read, Update, Delete)
├── database.py        # Database connection and session management
├── config.py          # Application settings and configuration
├── docker-compose.yml # Docker services (MySQL, phpMyAdmin)
├── .env               # Environment variables
├── Pipfile            # Python dependencies
└── alembic/           # Database migration scripts
```

## Getting Started

### Prerequisites

- Python 3.11+
- Docker with Compose v2 (`docker compose`): Docker Desktop, [Colima](https://github.com/abiosoft/colima),
  or any other Docker engine
- Pipenv (or pip)

> **Using Colima?** Start it before any `docker` command with `colima start`, and stop it
> afterwards with `colima stop`. Keep the project under your home folder: Colima only shares
> your home folder with containers by default.

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd fast-api-sqlalchemy-sample-project
   ```

2. **Install dependencies**
   ```bash
   pipenv install
   ```

3. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Start MySQL database**
   ```bash
   docker compose up -d mysql
   docker compose ps    # wait until fastapi_mysql shows "(healthy)"
   ```
   The container's MySQL is published on **`localhost:3307`** (not 3306), so it doesn't clash
   with a MySQL server already running on your machine. `.env.example` sets `DB_PORT=3307`
   to match.

5. **Run the application**
   ```bash
   pipenv run dev
   ```

The API will be available at `http://localhost:8000`

6. **Stop the containers when you're done**
   ```bash
   docker compose down       # keeps the database volume
   docker compose down -v    # also deletes the data
   ```

## API Endpoints

### Health Check
- `GET /` - Welcome message
- `GET /health` - Health check with database connection status

### Users
- `POST /users/` - Create a new user
- `GET /users/` - List all users (with pagination)
- `GET /users/{user_id}` - Get user by ID

### Items
- `POST /users/{user_id}/items/` - Create item for a user
- `GET /items/` - List all items (with pagination)

## API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Example Usage

### Create a User
```bash
curl -X POST http://localhost:8000/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user_1@example.com",
    "username": "johndoe",
    "password": "secure_password_123"
  }'
```

### Create an Item
```bash
curl -X POST http://localhost:8000/users/1/items/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My 1st Item",
    "description": "This is a test item"
  }'
```

### Get All Users
```bash
curl http://localhost:8000/users/
```

## Database Management

### phpMyAdmin
Access phpMyAdmin at `http://localhost:8080` for visual database management.

### Database Migrations
```bash
# Create a new migration
pipenv run alembic revision --autogenerate -m "description"

# Apply migrations
pipenv run migrate
```

## Development Scripts

```bash
pipenv run dev          # Start development server with auto-reload
pipenv run start        # Start production server
pipenv run test         # Run tests
pipenv run format       # Format code with Black
pipenv run lint         # Lint code with Flake8
pipenv run type-check   # Type check with mypy
```

## Key Learning Points

### 1. Database Models (SQLAlchemy)
- Defining tables using declarative base
- Column types and constraints
- Relationships (one-to-many)
- Cascade delete operations

### 2. Pydantic Schemas
- Request/response validation
- Data serialization
- Type hints and validation rules
- Separating create/read schemas

### 3. Database Sessions
- Connection pooling
- Session management with dependency injection
- Transaction handling
- Connection health checks

### 4. Password Security
- Bcrypt hashing
- Secure password storage
- Never storing plain text passwords

### 5. API Design
- RESTful endpoint structure
- HTTP status codes
- Error handling
- Request/response models

## Configuration

The application uses environment variables for configuration:

```env
# Database
DB_USER=
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=3307          # docker-compose publishes MySQL on 3307
DB_NAME=fastapi_db

# Docker MySQL container (read by docker-compose; the app ignores these)
MYSQL_ROOT_PASSWORD=
MYSQL_DATABASE=fastapi_db
MYSQL_USER=
MYSQL_PASSWORD=

# Application
APP_NAME='FastAPI MySQL App'
DEBUG=True

# Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Troubleshooting

### Database Connection Issues
- Ensure MySQL container is running and healthy: `docker compose ps`
- Check database credentials in `.env`
- Verify port 3307 is not in use: `lsof -nP -iTCP:3307 -sTCP:LISTEN`
- `.env` changes to `MYSQL_*` only take effect on a fresh volume: MySQL keeps the passwords it
  was first created with. Reset with `docker compose down -v`, then `docker compose up -d`.

### "Cannot connect to the Docker daemon"
Docker isn't running. Start Docker Desktop, or run `colima start` if you use Colima.

### MySQL container exits on first start
If the logs (`docker compose logs mysql`) show *"Can't initialize batch_readline - may be the
input source is a directory"*, `init.sql` is a directory instead of a file. Docker creates a
directory when the file is missing. Fix it with `rm -r init.sql && git checkout init.sql`.

### Password Special Characters
The application handles special characters in database passwords by URL encoding them automatically.

## License
MIT License - feel free to use this project for learning purposes.

