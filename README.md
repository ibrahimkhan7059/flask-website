# Python Flask Website

A modern web application built with Flask featuring user authentication, database integration, and a responsive design.

## Features

- **Landing Page**: Beautiful, responsive home page with modern gradient design
- **User Authentication**: Secure login/register system with password hashing
- **Database Integration**: SQLite database with SQLAlchemy ORM
- **Session Management**: Secure user sessions
- **Responsive Design**: Mobile-first design using Bootstrap 5
- **Modern UI**: Glass-morphism effects and smooth animations

## Setup Instructions

### Prerequisites

- Python 3.7+ installed on your system
- pip (Python package manager)

### Installation

1. **Navigate to the project directory:**
   ```powershell
   cd "c:\Users\IK\Desktop\labmid"
   ```

2. **Create a virtual environment (recommended):**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install required packages:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```powershell
   python app.py
   ```

5. **Open your browser and go to:**
   ```
   http://127.0.0.1:5000
   ```

## File Structure

```
labmid/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── users.db              # SQLite database (created automatically)
├── templates/
│   ├── base.html         # Base template with navigation and styling
│   ├── index.html        # Landing page
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   └── dashboard.html    # User dashboard
└── README.md             # This file
```

## Usage

1. **Home Page**: Visit the landing page to see the website overview
2. **Register**: Create a new account with username, email, and password
3. **Login**: Sign in with your credentials
4. **Dashboard**: Access your personal dashboard after logging in
5. **Logout**: Securely end your session

## Security Features

- Password hashing using Werkzeug's security functions
- Session-based authentication
- CSRF protection via Flask's secret key
- Input validation and sanitization

## Database Schema

### User Table
- `id`: Primary key (Integer)
- `username`: Unique username (String, 80 chars)
- `email`: Unique email address (String, 120 chars)
- `password_hash`: Hashed password (String, 120 chars)
- `created_at`: Account creation timestamp (DateTime)

## Customization

- **Secret Key**: Change the `SECRET_KEY` in `app.py` for production
- **Database**: Modify `SQLALCHEMY_DATABASE_URI` to use different databases
- **Styling**: Edit CSS in `templates/base.html` to customize the appearance
- **Features**: Add new routes and templates as needed

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Icons**: Font Awesome
- **Security**: Werkzeug password hashing

## Production Deployment

For production deployment:

1. Change the `SECRET_KEY` to a secure random string
2. Set `app.run(debug=False)`
3. Use a production WSGI server like Gunicorn
4. Consider using PostgreSQL or MySQL instead of SQLite
5. Implement additional security measures (HTTPS, rate limiting, etc.)

## License

This project is open source and available under the MIT License.
