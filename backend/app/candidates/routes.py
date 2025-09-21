"""
Candidate routes for PMIS Matchmaking System
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.candidate_profile import CandidateProfile
import logging

candidates_bp = Blueprint('candidates', __name__)

@candidates_bp.route('/profile', methods=['GET', 'POST', 'PUT'])
@jwt_required()
def manage_profile():
    """Get, create, or update candidate profile"""
    try:
        user_id = get_jwt_identity()
        
        if request.method == 'GET':
            profile = CandidateProfile.query.filter_by(user_id=user_id).first()
            if not profile:
                return jsonify({'message': 'Profile not found'}), 404
            return jsonify(profile.to_dict()), 200
        
        elif request.method == 'POST':
            data = request.get_json()
            profile = CandidateProfile(
                user_id=user_id,
                first_name=data.get('first_name', ''),
                last_name=data.get('last_name', ''),
                phone=data.get('phone', ''),
                skills=data.get('skills', []),
                education=data.get('education', ''),
                experience=data.get('experience', ''),
                preferences=data.get('preferences', {})
            )
            db.session.add(profile)
            db.session.commit()
            return jsonify(profile.to_dict()), 201
        
        elif request.method == 'PUT':
            data = request.get_json()
            profile = CandidateProfile.query.filter_by(user_id=user_id).first()
            if not profile:
                return jsonify({'message': 'Profile not found'}), 404
            
            profile.first_name = data.get('first_name', profile.first_name)
            profile.last_name = data.get('last_name', profile.last_name)
            profile.phone = data.get('phone', profile.phone)
            profile.skills = data.get('skills', profile.skills)
            profile.education = data.get('education', profile.education)
            profile.experience = data.get('experience', profile.experience)
            profile.preferences = data.get('preferences', profile.preferences)
            
            db.session.commit()
            return jsonify(profile.to_dict()), 200
            
    except Exception as e:
        logging.error(f"Candidate profile error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500

@candidates_bp.route('/applications', methods=['GET'])
@jwt_required()
def get_applications():
    """Get candidate applications"""
    try:
        user_id = get_jwt_identity()
        # TODO: Implement application fetching
        return jsonify({'applications': []}), 200
    except Exception as e:
        logging.error(f"Get applications error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500

@candidates_bp.route('/recommendations', methods=['GET'])
@jwt_required()
def get_recommendations():
    """Get AI-powered recommendations"""
    try:
        user_id = get_jwt_identity()
        # TODO: Implement recommendation fetching
        return jsonify({'recommendations': []}), 200
    except Exception as e:
        logging.error(f"Get recommendations error: {str(e)}")
        return jsonify({'message': 'Internal server error'}), 500