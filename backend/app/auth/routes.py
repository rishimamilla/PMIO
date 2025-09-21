"""
Authentication routes for PMIS Matchmaking System
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.user import User
from app.auth.utils import (
    authenticate_user, register_user, create_tokens, get_current_user,
    logout_user, validate_email, validate_password
)
from app.models.audit_log import AuditLog
import logging

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'message': 'No data provided'}), 400
        
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        role = data.get('role', 'candidate')
        
        # Validate required fields
        if not email or not password:
            return jsonify({'message': 'Email and password are required'}), 400
        
        # Validate role
        valid_roles = ['candidate', 'company', 'admin', 'ministry_official']
        if role not in valid_roles:
            return jsonify({'message': 'Invalid role'}), 400
        
        # Get client information
        ip_address = request.remote_addr
        user_agent = request.headers.get('User-Agent')
        
        # Register user
        user, error = register_user(email, password, role, ip_address, user_agent)
        
        if error:
            return jsonify({'message': error}), 400
        
        # Create tokens
        access_token, refresh_token = create_tokens(user)
        
        return jsonify({
            'message': 'User registered successfully',
            'user': user.to_dict(),
            'access_token': access_token,
            'refresh_token': refresh_token
        }), 201
        
    except Exception as e:
        logging.error(f"Registration error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'message': 'No data provided'}), 400
        
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        
        if not email or not password:
            return jsonify({'message': 'Email and password are required'}), 400
        
        # Get client information
        ip_address = request.remote_addr
        user_agent = request.headers.get('User-Agent')
        
        # Authenticate user
        user, error = authenticate_user(email, password, ip_address, user_agent)
        
        if error:
            return jsonify({'message': error}), 401
        
        # Create tokens
        access_token, refresh_token = create_tokens(user)
        
        return jsonify({
            'message': 'Login successful',
            'user': user.to_dict(),
            'access_token': access_token,
            'refresh_token': refresh_token
        }), 200
        
    except Exception as e:
        logging.error(f"Login error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500

@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    """Logout user"""
    try:
        logout_user()
        return jsonify({'message': 'Logout successful'}), 200
    except Exception as e:
        logging.error(f"Logout error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500

@auth_bp.route('/refresh', methods=['POST'])
@jwt_required(refresh=True)
def refresh():
    """Refresh access token"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user or not user.is_active:
            return jsonify({'message': 'User not found or inactive'}), 401
        
        # Create new access token
        from flask_jwt_extended import create_access_token
        access_token = create_access_token(
            identity=user.id,
            additional_claims={
                'email': user.email,
                'role': user.role
            }
        )
        
        return jsonify({
            'access_token': access_token
        }), 200
        
    except Exception as e:
        logging.error(f"Token refresh error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def get_current_user_info():
    """Get current user information"""
    try:
        user = get_current_user()
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        user_data = user.to_dict()
        
        # Add profile information based on role
        if user.role == 'candidate' and user.candidate_profile:
            user_data['profile'] = user.candidate_profile.to_dict()
        elif user.role == 'company' and user.company_profile:
            user_data['profile'] = user.company_profile.to_dict()
        
        return jsonify({
            'user': user_data
        }), 200
        
    except Exception as e:
        logging.error(f"Get user info error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500

@auth_bp.route('/change-password', methods=['POST'])
@jwt_required()
def change_password():
    """Change user password"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'message': 'No data provided'}), 400
        
        current_password = data.get('current_password', '')
        new_password = data.get('new_password', '')
        
        if not current_password or not new_password:
            return jsonify({'message': 'Current password and new password are required'}), 400
        
        user = get_current_user()
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        # Verify current password
        from app.auth.utils import verify_password
        if not verify_password(current_password, user.password_hash):
            return jsonify({'message': 'Current password is incorrect'}), 400
        
        # Validate new password
        is_valid, message = validate_password(new_password)
        if not is_valid:
            return jsonify({'message': message}), 400
        
        # Update password
        from app.auth.utils import hash_password
        user.password_hash = hash_password(new_password)
        db.session.commit()
        
        # Log password change
        AuditLog.log_action(
            user_id=user.id,
            action='password_changed',
            resource_type='user',
            resource_id=user.id
        )
        
        return jsonify({'message': 'Password changed successfully'}), 200
        
    except Exception as e:
        logging.error(f"Change password error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500

@auth_bp.route('/forgot-password', methods=['POST'])
def forgot_password():
    """Send password reset email"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'message': 'No data provided'}), 400
        
        email = data.get('email', '').strip().lower()
        
        if not email:
            return jsonify({'message': 'Email is required'}), 400
        
        if not validate_email(email):
            return jsonify({'message': 'Invalid email format'}), 400
        
        user = User.query.filter_by(email=email).first()
        
        # Always return success to prevent email enumeration
        if user:
            # TODO: Implement email sending for password reset
            # For now, just log the request
            AuditLog.log_action(
                user_id=user.id,
                action='password_reset_requested',
                resource_type='user',
                resource_id=user.id
            )
        
        return jsonify({'message': 'If the email exists, a password reset link has been sent'}), 200
        
    except Exception as e:
        logging.error(f"Forgot password error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500

@auth_bp.route('/verify-email', methods=['POST'])
@jwt_required()
def verify_email():
    """Verify user email"""
    try:
        user = get_current_user()
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        if user.is_verified:
            return jsonify({'message': 'Email is already verified'}), 400
        
        # TODO: Implement email verification logic
        # For now, just mark as verified
        user.is_verified = True
        db.session.commit()
        
        # Log email verification
        AuditLog.log_action(
            user_id=user.id,
            action='email_verified',
            resource_type='user',
            resource_id=user.id
        )
        
        return jsonify({'message': 'Email verified successfully'}), 200
        
    except Exception as e:
        logging.error(f"Email verification error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500
