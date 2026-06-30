# Secure Login System

A Flask web application for user registration and authentication with bcrypt password hashing, session management, and a MySQL backend.

## Features

- User registration with validation (username, email, password)
- Secure login with bcrypt password verification
- Session-based authentication for protected routes
- Password strength meter with live suggestions on the register page
- Show/hide password toggles
- Flash messages for success and error feedback
- Protected dashboard showing account information

## Tech Stack

| Layer      | Technology              |
|------------|-------------------------|
| Backend    | Python, Flask           |
| Database   | MySQL                   |
| Security   | bcrypt, Flask sessions  |
| Frontend   | HTML, CSS, JavaScript   |

## Project Structure

```
secure login/
├── app.py                  # Flask routes and application entry point
├── auth.py                 # Authentication helper functions
├── config.py               # App and database configuration
├── database.py             # MySQL connection setup
├── requirements.txt        # Python dependencies
├── database/
│   └── secure_login.sql    # Database schema and sample data
├── static/
│   ├── style.css           # Styles
│   └── script.js           # Password strength and UI logic
└── templates/
    ├── index.html          # Home page
    ├── register.html       # Registration form
    ├── login.html          # Login form
    └── dashboard.html      # Authenticated user dashboard
```

## Prerequisites

- Python 3.8+
- MySQL Server
- pip

## Setup

### 1. Clone or download the project

```bash
cd "secure login"
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

Update `config.py` with your MySQL credentials:

```python
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "your_password"
DB_NAME = "secure_login"
```

Also set a strong `SECRET_KEY` for Flask sessions:

```python
SECRET_KEY = "your_secret_key_here"
```

### 5. Create the database

Run the SQL script in MySQL Workbench or from the command line:

```bash
mysql -u root -p < database/secure_login.sql
```

This creates:

- `users` — stores user accounts with bcrypt-hashed passwords
- `login_history` — optional table for tracking login attempts (not yet wired into the app)

## Running the Application

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Routes

| Route        | Method   | Description                          |
|--------------|----------|--------------------------------------|
| `/`          | GET      | Home page with Register / Login links |
| `/register`  | GET/POST | Create a new account                 |
| `/login`     | GET/POST | Sign in to an existing account       |
| `/dashboard` | GET      | Protected page (requires login)      |
| `/logout`    | GET      | Clear session and return to login    |

## Password Requirements

- Minimum 8 characters
- Maximum 12 characters
- Must match the confirm password field

The register page also provides a client-side strength meter with suggestions for uppercase letters, numbers, and special characters.

## Security Notes

- Passwords are hashed with bcrypt before being stored in the database
- SQL queries use parameterized statements to reduce injection risk
- The dashboard route checks for an active session before rendering
- Change the default `SECRET_KEY` and database password before deploying

## Troubleshooting

**Database connection failed**

- Confirm MySQL is running
- Verify credentials in `config.py` match your MySQL setup
- Ensure the `secure_login` database exists (run `secure_login.sql`)

**Access denied for user 'root'@'localhost'**

- Check that `DB_PASSWORD` in `config.py` matches your MySQL root password

**Username or Email already exists**

- Choose a different username or email, or remove the existing row from the `users` table

## License

This project is for educational purposes.
