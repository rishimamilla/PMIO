"""
Authentication tests for PMIS Matchmaking System
"""

import pytest
import json
from app import create_app, db
from app.models.user import User
from app.auth.utils import hash_password

@pytest.fixture
def app():
    """Create test application"""
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['WTF_CSRF_ENABLED'] = False
    
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()

@pytest.fixture
def auth_headers(client):
    """Get authentication headers"""
    # Register a test user
    response = client.post('/api/auth/register', 
        json={
            'email': 'test@example.com',
            'password': 'TestPassword123!',
            'role': 'candidate'
        }
    )
    
    # Login to get token
    response = client.post('/api/auth/login',
        json={
            'email': 'test@example.com',
            'password': 'TestPassword123!'
        }
    )
    
    data = json.loads(response.data)
    token = data['access_token']
    
    return {'Authorization': f'Bearer {token}'}

def test_register_success(client):
    """Test successful user registration"""
    response = client.post('/api/auth/register',
        json={
            'email': 'newuser@example.com',
            'password': 'NewPassword123!',
            'role': 'candidate'
        }
    )
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert 'access_token' in data
    assert 'user' in data
    assert data['user']['email'] == 'newuser@example.com'

def test_register_invalid_email(client):
    """Test registration with invalid email"""
    response = client.post('/api/auth/register',
        json={
            'email': 'invalid-email',
            'password': 'TestPassword123!',
            'role': 'candidate'
        }
    )
    
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'Invalid email format' in data['message']

def test_register_weak_password(client):
    """Test registration with weak password"""
    response = client.post('/api/auth/register',
        json={
            'email': 'test@example.com',
            'password': 'weak',
            'role': 'candidate'
        }
    )
    
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'Password must be at least 8 characters long' in data['message']

def test_register_duplicate_email(client):
    """Test registration with duplicate email"""
    # First registration
    client.post('/api/auth/register',
        json={
            'email': 'duplicate@example.com',
            'password': 'TestPassword123!',
            'role': 'candidate'
        }
    )
    
    # Second registration with same email
    response = client.post('/api/auth/register',
        json={
            'email': 'duplicate@example.com',
            'password': 'TestPassword123!',
            'role': 'candidate'
        }
    )
    
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'User with this email already exists' in data['message']

def test_login_success(client):
    """Test successful login"""
    # Register user first
    client.post('/api/auth/register',
        json={
            'email': 'login@example.com',
            'password': 'TestPassword123!',
            'role': 'candidate'
        }
    )
    
    # Login
    response = client.post('/api/auth/login',
        json={
            'email': 'login@example.com',
            'password': 'TestPassword123!'
        }
    )
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'access_token' in data
    assert 'user' in data

def test_login_invalid_credentials(client):
    """Test login with invalid credentials"""
    response = client.post('/api/auth/login',
        json={
            'email': 'nonexistent@example.com',
            'password': 'WrongPassword123!'
        }
    )
    
    assert response.status_code == 401
    data = json.loads(response.data)
    assert 'Invalid email or password' in data['message']

def test_get_current_user(client, auth_headers):
    """Test getting current user information"""
    response = client.get('/api/auth/me', headers=auth_headers)
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'user' in data
    assert data['user']['email'] == 'test@example.com'

def test_get_current_user_unauthorized(client):
    """Test getting current user without authentication"""
    response = client.get('/api/auth/me')
    
    assert response.status_code == 401

def test_logout(client, auth_headers):
    """Test user logout"""
    response = client.post('/api/auth/logout', headers=auth_headers)
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'Logout successful' in data['message']

def test_change_password_success(client, auth_headers):
    """Test successful password change"""
    response = client.post('/api/auth/change-password',
        json={
            'current_password': 'TestPassword123!',
            'new_password': 'NewPassword123!'
        },
        headers=auth_headers
    )
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'Password changed successfully' in data['message']

def test_change_password_wrong_current(client, auth_headers):
    """Test password change with wrong current password"""
    response = client.post('/api/auth/change-password',
        json={
            'current_password': 'WrongPassword123!',
            'new_password': 'NewPassword123!'
        },
        headers=auth_headers
    )
    
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'Current password is incorrect' in data['message']

def test_change_password_weak_new(client, auth_headers):
    """Test password change with weak new password"""
    response = client.post('/api/auth/change-password',
        json={
            'current_password': 'TestPassword123!',
            'new_password': 'weak'
        },
        headers=auth_headers
    )
    
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'Password must be at least 8 characters long' in data['message']
