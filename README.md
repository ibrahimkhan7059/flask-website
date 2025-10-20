# 🌟 Python Flask Website

A modern, secure web application built with Flask featuring user authentication, database integration, and responsive design.

![Flask](https://img.shields.io/badge/flask-%23000.svg?style=for-the-badge&logo=flask&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)
![Bootstrap](https://img.shields.io/badge/bootstrap-%23563D7C.svg?style=for-the-badge&logo=bootstrap&logoColor=white)

## 🚀 Features

- **🏠 Landing Page**: Beautiful, responsive home page with modern gradient design
- **🔐 User Authentication**: Secure login/register system with password hashing
- **🗄️ Database Integration**: SQLite database with SQLAlchemy ORM
- **🛡️ Session Management**: Secure user sessions
- **📱 Responsive Design**: Mobile-first design using Bootstrap 5
- **✨ Modern UI**: Glass-morphism effects and smooth animations
- **🔒 Security**: Password hashing, CSRF protection, input validation

## 📸 Screenshots

### Landing Page
![Landing Page](https://via.placeholder.com/800x400/667eea/ffffff?text=Modern+Landing+Page)

### Login System
![Login Page](https://via.placeholder.com/800x400/764ba2/ffffff?text=Secure+Login+System)

### User Dashboard
![Dashboard](https://via.placeholder.com/800x400/667eea/ffffff?text=User+Dashboard)

## 🛠️ Setup Instructions

### Prerequisites

- Python 3.7+ installed on your system
- pip (Python package manager)
- Git (for version control)

### 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/flask-website.git
   cd flask-website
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
