# Django Login App with Dashboard

A complete Django/DRF login application with username/password authentication and a dashboard redirect.

## Features

- User login with username and password
- Session-based authentication
- Dashboard page (protected, requires login)
- RESTful API endpoints
- Responsive UI
- User logout functionality
- User detail API endpoint

## Project Structure

```
login_project/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── login_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
├── login_app/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   ├── views.py
└── templates/
    ├── base.html
    ├── login.html
    └── dashboard.html
```

## Installation

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Migrations

```bash
python manage.py migrate
```

### 3. Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account. You can use this account to login.

## Running the Application

```bash
python manage.py runserver
```

The application will be available at: `http://localhost:8000`

## URLs

### Web Routes
- **Login Page**: `http://localhost:8000/login/`
- **Dashboard**: `http://localhost:8000/dashboard/`

### API Endpoints
- **Login (API)**: `POST /api/login/`
  - Body: `{"username": "user", "password": "pass"}`
  - Response: User data and redirect URL
  
- **Logout (API)**: `POST /api/logout/`
  - Requires authentication
  
- **User Details (API)**: `GET /api/user/`
  - Requires authentication
  - Returns: Current user information

## Usage

### 1. Access the Login Page
Navigate to `http://localhost:8000/login/`

### 2. Enter Credentials
- Username: (use the superuser username created during setup)
- Password: (use the superuser password)

### 3. Success
- Upon successful login, you'll be redirected to the dashboard
- The dashboard displays your user information

### 4. Logout
Click the "Logout" button on the dashboard to logout

## API Usage Examples

### Login via API
```bash
curl -X POST http://localhost:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "password"}'
```

### Get User Details
```bash
curl -X GET http://localhost:8000/api/user/ \
  -b "sessionid=YOUR_SESSION_ID"
```

### Logout via API
```bash
curl -X POST http://localhost:8000/api/logout/ \
  -b "sessionid=YOUR_SESSION_ID"
```

## Testing with Admin Interface

1. Go to `http://localhost:8000/admin/`
2. Login with your superuser credentials
3. Navigate to Users to manage user accounts

## Security Notes

⚠️ **For Production:**
- Change `SECRET_KEY` in `settings.py`
- Set `DEBUG = False`
- Set proper `ALLOWED_HOSTS`
- Use HTTPS
- Store sensitive data in environment variables
- Use a production database (PostgreSQL, MySQL, etc.)

## Technologies Used

- Django 4.2.0
- Django REST Framework 3.14.0
- SQLite (development)
- HTML5/CSS3/JavaScript

## Next Steps

To extend this application:
- Add user registration endpoint
- Implement email verification
- Add password reset functionality
- Implement JWT tokens for API authentication
- Add user profile customization
- Implement role-based access control (RBAC)
