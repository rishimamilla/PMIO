"""
Company routes for PMIS Matchmaking System
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.company_profile import CompanyProfile
import logging

companies_bp = Blueprint('companies', __name__)

@companies_bp.route('/profile', methods=['GET', 'POST', 'PUT'])
@jwt_required()
def manage_profile():
    """Get, create, or update company profile"""
    try:
        user_id = get_jwt_identity()
        
        if request.method == 'GET':
            profile = CompanyProfile.query.filter_by(user_id=user_id).first()
            if not profile:
                return jsonify({'message': 'Profile not found'}), 404
            return jsonify(profile.to_dict()), 200
        
        elif request.method == 'POST':
            data = request.get_json()
            profile = CompanyProfile(
                user_id=user_id,
                company_name=data.get('company_name', ''),
                industry=data.get('industry', ''),
                size=data.get('size', ''),
                description=data.get('description', ''),
                website=data.get('website', ''),
                location=data.get('location', ''),
                contact_person=data.get('contact_person', ''),
                contact_email=data.get('contact_email', ''),
                contact_phone=data.get('contact_phone', '')
            )
            db.session.add(profile)
            db.session.commit()
            return jsonify(profile.to_dict()), 201
        
        elif request.method == 'PUT':
            data = request.get_json()
            profile = CompanyProfile.query.filter_by(user_id=user_id).first()
            if not profile:
                return jsonify({'message': 'Profile not found'}), 404
            
            profile.company_name = data.get('company_name', profile.company_name)
            profile.industry = data.get('industry', profile.industry)
            profile.size = data.get('size', profile.size)
            profile.description = data.get('description', profile.description)
            profile.website = data.get('website', profile.website)
            profile.location = data.get('location', profile.location)
            profile.contact_person = data.get('contact_person', profile.contact_person)
            profile.contact_email = data.get('contact_email', profile.contact_email)
            profile.contact_phone = data.get('contact_phone', profile.contact_phone)
            
            db.session.commit()
            return jsonify(profile.to_dict()), 200
            
    except Exception as e:
        logging.error(f"Company profile error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500

@companies_bp.route('/internships', methods=['GET', 'POST'])
@jwt_required()
def manage_internships():
    """Get or create internships"""
    try:
        user_id = get_jwt_identity()
        
        if request.method == 'GET':
            # TODO: Implement internship fetching
            return jsonify({'internships': []}), 200
        
        elif request.method == 'POST':
            # TODO: Implement internship creation
            return jsonify({'message': 'Internship created'}), 201
            
    except Exception as e:
        logging.error(f"Company internships error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500
