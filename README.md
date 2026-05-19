# Healthcare Backend API

A Django REST Framework backend for managing healthcare data including patients, doctors, and their mappings. This project implements JWT authentication, RESTful APIs, and uses PostgreSQL as the production database.

## Features

- **JWT Authentication**: Secure user authentication using djangorestframework-simplejwt
- **User Registration & Login**: Custom registration endpoint with email validation
- **Patient Management**: Create, read, update, and delete patient records
- **Doctor Management**: Manage doctor records with specialization and contact info
- **Patient-Doctor Mapping**: Assign doctors to patients with duplicate prevention
- **Custom Error Handling**: Comprehensive validation and error responses
- **PostgreSQL Support**: Production-ready database configuration

## Requirements

- Python 3.8+
- Django 4.2+
- PostgreSQL (for production)
- PostgreSQL Client Library

## Installation

### 1. Clone and Setup Virtual Environment

```bash
cd Django_Project
python -m venv .venv

# On Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# On macOS/Linux
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Copy `.env.example` to `.env` and update the values:

```bash
cp .env.example .env
```

**For Development (with SQLite):**
```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

**For Production (with PostgreSQL):**
```
SECRET_KEY=change-this-to-a-secure-key
DEBUG=False
ALLOWED_HOSTS=your-domain.com
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your-secure-password
DB_HOST=localhost
DB_PORT=5433
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
```

### 4. Database Setup

#### Option A: PostgreSQL with Docker Compose

```bash
docker compose up -d
```

#### Option B: Local PostgreSQL

Make sure PostgreSQL is running and create a database:

```sql
CREATE DATABASE healthcare_db;
CREATE USER postgres WITH PASSWORD 'password';
ALTER ROLE postgres SET client_encoding TO 'utf8';
ALTER ROLE postgres SET default_transaction_isolation TO 'read committed';
ALTER ROLE postgres SET default_transaction_deferrable TO on;
ALTER ROLE postgres SET default_transaction_level TO 'read committed';
GRANT ALL PRIVILEGES ON DATABASE healthcare_db TO postgres;
```

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Start Development Server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### Authentication APIs

- **POST** `/api/auth/register/` - Register a new user
  - **Payload**: `{ "name": "John Doe", "email": "john@example.com", "password": "securepass123" }`
  - **Response**: User details with ID and username

- **POST** `/api/auth/login/` - Log in and receive JWT token
  - **Payload**: `{ "username": "email@example.com", "password": "securepass123" }`
  - **Response**: `{ "access": "token_here", "refresh": "token_here" }`

- **POST** `/api/auth/token/refresh/` - Refresh access token
  - **Payload**: `{ "refresh": "token_here" }`
  - **Response**: `{ "access": "new_token_here" }`

### Patient Management APIs

- **GET** `/api/patients/` - List all patients (created by authenticated user)
- **POST** `/api/patients/` - Create a new patient
  - **Payload**: `{ "name": "Jane Doe", "age": 30, "gender": "F", "address": "123 Main St" }`
  
- **GET** `/api/patients/<id>/` - Get patient details
- **PUT** `/api/patients/<id>/` - Update patient
- **DELETE** `/api/patients/<id>/` - Delete patient

### Doctor Management APIs

- **GET** `/api/doctors/` - List all doctors
- **POST** `/api/doctors/` - Create a new doctor
  - **Payload**: `{ "name": "Dr. Smith", "specialization": "Cardiology", "phone": "555-0100" }`
  
- **GET** `/api/doctors/<id>/` - Get doctor details
- **PUT** `/api/doctors/<id>/` - Update doctor
- **DELETE** `/api/doctors/<id>/` - Delete doctor

### Patient-Doctor Mapping APIs

- **GET** `/api/mappings/` - List all patient-doctor mappings
- **POST** `/api/mappings/` - Assign a doctor to a patient
  - **Payload**: `{ "patient": 1, "doctor": 1 }`
  
- **GET** `/api/mappings/<patient_id>/` - Get all doctors assigned to a patient
- **DELETE** `/api/mappings/<id>/` - Remove a doctor from a patient

## Authentication

All endpoints except registration and login require JWT authentication. Include the token in request headers:

```
Authorization: Bearer <your_access_token>
```

## Testing the API

### Using cURL

```bash
# Register
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@test.com","password":"testpass123"}'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"john@test.com","password":"testpass123"}'

# Create Patient (use access token from login)
curl -X POST http://localhost:8000/api/patients/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{"name":"Jane Smith","age":28,"gender":"F","address":"456 Oak Ave"}'
```

### Using Python Script

Run the included test script:

```bash
python test_api.py
```

### Using Postman

1. Import the API collection (if available)
2. Set up environment variables for `base_url` and `access_token`
3. Use the pre-configured requests

## Error Handling

The API returns standardized error responses:

```json
{
  "detail": "Error message here"
}
```

Common error codes:
- **400 Bad Request**: Validation error (duplicate mapping, invalid data)
- **401 Unauthorized**: Missing or invalid authentication token
- **403 Forbidden**: User lacks permission
- **404 Not Found**: Resource not found
- **500 Internal Server Error**: Server error

## Project Structure

```
Django_Project/
├── core/
│   ├── models.py           # Patient, Doctor, Mapping models
│   ├── views.py            # ViewSets and API views
│   ├── serializers.py      # Serializers with validation
│   ├── exceptions.py       # Custom exception classes
│   ├── urls.py             # API URL routing
│   ├── apps.py
│   └── migrations/
├── healthcare/
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL config
│   ├── wsgi.py
│   └── asgi.py
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md
```

## Security Notes

- **Development**: Uses SQLite by default for quick testing
- **Production**: Must use PostgreSQL and configure environment variables
- **Secret Key**: Change `SECRET_KEY` in `.env` for production
- **Debug Mode**: Always set `DEBUG=False` in production
- **HTTPS**: Enable `SECURE_SSL_REDIRECT=True` for production
- **CORS**: Configure `ALLOWED_HOSTS` for your domain

## Database

The project supports both:
- **SQLite** (default for development)
- **PostgreSQL** (required for production)

Configure via environment variables. PostgreSQL is required per assignment specifications.

## Dependencies

See `requirements.txt` for full list:
- Django 4.2+
- Django REST Framework 3.14+
- djangorestframework-simplejwt 5.2+
- psycopg2-binary 2.9+ (PostgreSQL driver)
- python-dotenv 1.0+ (Environment management)

## License

This project is created as part of a Django assignment.

