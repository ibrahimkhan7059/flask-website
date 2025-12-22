from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

# Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered!', 'error')
            return render_template('register.html')
        
        # Create new user
        user = User(username=username, email=email)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    return render_template('dashboard.html', user=user)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out!', 'info')
    return redirect(url_for('home'))

@app.route('/health')
def health_check():
    """Health check endpoint for Jenkins and monitoring"""
    try:
        # Test database connectivity
        from sqlalchemy import text
        db.session.execute(text('SELECT 1'))
        return {
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'version': '1.0.0',
            'database': 'connected'
        }, 200
    except Exception as e:
        return {
            'status': 'unhealthy',
            'timestamp': datetime.utcnow().isoformat(),
            'error': str(e)
        }, 500

@app.route('/metrics')
def metrics():
    """Prometheus-formatted metrics endpoint for monitoring"""
    try:
        user_count = User.query.count()
        uptime_status = 1  # 1 for healthy, 0 for unhealthy
        
        # Return Prometheus formatted metrics
        metrics_data = f"""# HELP flask_app_users_total Total number of registered users
# TYPE flask_app_users_total gauge
flask_app_users_total {user_count}

# HELP flask_app_uptime Application uptime status
# TYPE flask_app_uptime gauge
flask_app_uptime {uptime_status}

# HELP flask_app_requests_total Total number of requests served
# TYPE flask_app_requests_total counter
flask_app_requests_total 1

# HELP flask_app_info Application information
# TYPE flask_app_info gauge
flask_app_info{{version="1.0.0",name="flask-website"}} 1
"""
        
        return metrics_data, 200, {'Content-Type': 'text/plain; version=0.0.4; charset=utf-8'}
    except Exception as e:
        error_metrics = f"""# HELP flask_app_uptime Application uptime status
# TYPE flask_app_uptime gauge
flask_app_uptime 0
"""
        return error_metrics, 500, {'Content-Type': 'text/plain; version=0.0.4; charset=utf-8'}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    # Use host='0.0.0.0' to make it accessible from Docker
    app.run(host='0.0.0.0', port=5000, debug=True)
