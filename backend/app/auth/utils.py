"""
Authentication utilities for PMIS Matchmaking System
"""

from flask_jwt_extended import create_access_token, create_refresh_token, get_jwt_identity, get_jwt
from flask_bcrypt import Bcrypt
from app import db, bcrypt
from app.models.user import User
from app.models.audit_log import AuditLog
from datetime import datetime, timedelta
import re

# JWT blacklist for token revocation
blacklisted_tokens = set()

def hash_password(password):
    """Hash a password using bcrypt"""
    return bcrypt.generate_password_hash(password).decode('utf-8')

def verify_password(password, password_hash):
    """Verify a password against its hash"""
    return bcrypt.check_password_hash(password_hash, password)

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    
    if not re.search(r'\d', password):
        return False, "Password must contain at least one digit"
    
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False, "Password must contain at least one special character"
    
    return True, "Password is valid"

def create_tokens(user):
    """Create access and refresh tokens for user"""
    access_token = create_access_token(
        identity=user.id,
        additional_claims={
            'email': user.email,
            'role': user.role
        }
    )
    refresh_token = create_refresh_token(identity=user.id)
    
    return access_token, refresh_token

def authenticate_user(email, password, ip_address=None, user_agent=None):
    """Authenticate user with email and password"""
    if not validate_email(email):
        return None, "Invalid email format"
    
    user = User.query.filter_by(email=email.lower()).first()
    
    if not user:
        return None, "Invalid email or password"
    
    if not user.is_active:
        return None, "Account is deactivated"
    
    if user.is_locked():
        return None, "Account is temporarily locked due to multiple failed login attempts"
    
    if not verify_password(password, user.password_hash):
        user.increment_failed_login()
        AuditLog.log_action(
            user_id=user.id,
            action='login_failed',
            resource_type='user',
            resource_id=user.id,
            ip_address=ip_address,
            user_agent=user_agent
        )
        return None, "Invalid email or password"
    
    # Reset failed login attempts on successful login
    user.reset_failed_login()
    user.last_login = datetime.utcnow()
    db.session.commit()
    
    # Log successful login
    AuditLog.log_action(
        user_id=user.id,
        action='login_success',
        resource_type='user',
        resource_id=user.id,
        ip_address=ip_address,
        user_agent=user_agent
    )
    
    return user, None

def register_user(email, password, role, ip_address=None, user_agent=None):
    """Register a new user"""
    if not validate_email(email):
        return None, "Invalid email format"
    
    is_valid, message = validate_password(password)
    if not is_valid:
        return None, message
    
    # Check if user already exists
    existing_user = User.query.filter_by(email=email.lower()).first()
    if existing_user:
        return None, "User with this email already exists"
    
    # Create new user
    user = User(
        email=email.lower(),
        password_hash=hash_password(password),
        role=role
    )
    
    db.session.add(user)
    db.session.commit()
    
    # Log user registration
    AuditLog.log_action(
        user_id=user.id,
        action='user_registered',
        resource_type='user',
        resource_id=user.id,
        new_values={'email': user.email, 'role': user.role},
        ip_address=ip_address,
        user_agent=user_agent
    )
    
    return user, None

def get_current_user():
    """Get current authenticated user"""
    user_id = get_jwt_identity()
    if user_id:
        return User.query.get(user_id)
    return None

def require_role(required_role):
    """Decorator to require specific role"""
    def decorator(f):
        def decorated_function(*args, **kwargs):
            current_user = get_current_user()
            if not current_user:
                return {'message': 'Authentication required'}, 401
            
            if current_user.role != required_role and current_user.role != 'admin':
                return {'message': 'Insufficient permissions'}, 403
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def require_roles(required_roles):
    """Decorator to require one of multiple roles"""
    def decorator(f):
        def decorated_function(*args, **kwargs):
            current_user = get_current_user()
            if not current_user:
                return {'message': 'Authentication required'}, 401
            
            if current_user.role not in required_roles and current_user.role != 'admin':
                return {'message': 'Insufficient permissions'}, 403
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def revoke_token(jti):
    """Revoke a JWT token"""
    blacklisted_tokens.add(jti)

def is_token_revoked(jwt_payload):
    """Check if token is revoked"""
    jti = jwt_payload['jti']
    return jti in blacklisted_tokens

def logout_user():
    """Logout current user and revoke token"""
    jti = get_jwt()['jti']
    revoke_token(jti)
    
    current_user = get_current_user()
    if current_user:
        AuditLog.log_action(
            user_id=current_user.id,
            action='logout',
            resource_type='user',
            resource_id=current_user.id
        )
