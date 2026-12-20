# Employee Management REST API with Middleware

## Project Description

This project is a Python-based REST API developed using Flask. It demonstrates employee registration, login, JWT authentication and different middleware functionalities to improve API security, validation and request handling.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Flask-JWT-Extended
- Flask-Limiter
- Flask-CORS
- Postman

## Features

1. Employee Registration
2. Employee Login
3. JWT Authentication
4. Protected Employee Profile
5. Request and Response Logging Middleware
6. Error Handling Middleware
7. Request Validation Middleware
8. Rate Limiting Middleware
9. CORS Configuration
10. Password Hashing

## Project Structure

```text
python_REST_API_Project/
├── middleware/
├── models/
├── routes/
├── instance/
├── app.py
├── config.py
├── extensions.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set the JWT secret key.

For Windows PowerShell:

```powershell
$env:JWT_SECRET_KEY = (python -c "import secrets; print(secrets.token_hex(32))")
```

5. Start the application:

```bash
python app.py
```

6. Open the API at:

```text
http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/auth/register | Employee registration |
| POST | /api/auth/login | Employee login |
| GET | /api/employees/profile | View employee profile |
| GET | / | API home |

## Testing

The APIs and middleware functionalities are tested using Postman.

## Conclusion

This project demonstrates how middleware can improve a REST API through request logging, error handling, request validation, rate limiting and CORS configuration.