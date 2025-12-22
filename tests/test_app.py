import pytest
import sys
import os

# Add the parent directory to the path so we can import app
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app, db, User

@pytest.fixture
def client():
    """Create a test client for the Flask application."""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['WTF_CSRF_ENABLED'] = False
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

@pytest.fixture
def sample_user():
    """Create a sample user for testing."""
    user = User(username='testuser', email='test@example.com')
    user.set_password('testpassword')
    return user

def test_home_page(client):
    """Test the home page loads correctly."""
    response = client.get('/')
    assert response.status_code == 200
    assert b'Flask Website' in response.data or b'Home' in response.data

def test_health_check(client):
    """Test the health check endpoint."""
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'
    assert 'timestamp' in data
    assert data['database'] == 'connected'

def test_metrics_endpoint(client):
    """Test the metrics endpoint."""
    response = client.get('/metrics')
    assert response.status_code == 200
    data = response.get_json()
    assert 'total_users' in data
    assert 'timestamp' in data
    assert data['uptime'] == 'healthy'

def test_login_page(client):
    """Test the login page loads correctly."""
    response = client.get('/login')
    assert response.status_code == 200

def test_register_page(client):
    """Test the register page loads correctly."""
    response = client.get('/register')
    assert response.status_code == 200

def test_user_creation(client, sample_user):
    """Test user creation and password hashing."""
    with app.app_context():
        db.session.add(sample_user)
        db.session.commit()
        
        # Verify user exists
        user = User.query.filter_by(username='testuser').first()
        assert user is not None
        assert user.email == 'test@example.com'
        assert user.check_password('testpassword') == True
        assert user.check_password('wrongpassword') == False

def test_user_registration_flow(client):
    """Test the complete user registration flow."""
    response = client.post('/register', data={
        'username': 'newuser',
        'email': 'newuser@example.com',
        'password': 'newpassword'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    
    # Verify user was created
    with app.app_context():
        user = User.query.filter_by(username='newuser').first()
        assert user is not None

def test_user_login_flow(client):
    """Test the user login flow."""
    # First create a user
    with app.app_context():
        user = User(username='loginuser', email='login@example.com')
        user.set_password('loginpass')
        db.session.add(user)
        db.session.commit()
    
    # Test login
    response = client.post('/login', data={
        'username': 'loginuser',
        'password': 'loginpass'
    }, follow_redirects=True)
    
    assert response.status_code == 200

def test_dashboard_requires_login(client):
    """Test that dashboard requires authentication."""
    response = client.get('/dashboard', follow_redirects=True)
    assert response.status_code == 200
    # Should be redirected to login page

def test_logout(client):
    """Test user logout functionality."""
    # Login first
    with app.app_context():
        user = User(username='logoutuser', email='logout@example.com')
        user.set_password('logoutpass')
        db.session.add(user)
        db.session.commit()
    
    client.post('/login', data={
        'username': 'logoutuser',
        'password': 'logoutpass'
    })
    
    # Test logout
    response = client.get('/logout', follow_redirects=True)
    assert response.status_code == 200
