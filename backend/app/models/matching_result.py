"""
Matching result model for PMIS Matchmaking System
"""

from app import db
from datetime import datetime
import uuid

class MatchingResult(db.Model):
    """Matching result model for AI/ML matching"""
    __tablename__ = 'matching_results'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    candidate_id = db.Column(db.String(36), db.ForeignKey('candidate_profiles.id'), nullable=False, index=True)
    internship_id = db.Column(db.String(36), db.ForeignKey('internship_postings.id'), nullable=False, index=True)
    match_score = db.Column(db.Numeric(5, 2), nullable=False, index=True)
    skill_match_score = db.Column(db.Numeric(5, 2))
    education_match_score = db.Column(db.Numeric(5, 2))
    location_match_score = db.Column(db.Numeric(5, 2))
    experience_match_score = db.Column(db.Numeric(5, 2))
    policy_boost_score = db.Column(db.Numeric(5, 2))
    matching_algorithm_version = db.Column(db.String(50))
    matching_reasoning = db.Column(db.Text)  # Explainable AI reasoning
    status = db.Column(db.Enum('pending', 'processing', 'completed', 'failed', name='matching_status'), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<MatchingResult {self.candidate_id} -> {self.internship_id}: {self.match_score}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'candidate_id': self.candidate_id,
            'internship_id': self.internship_id,
            'match_score': float(self.match_score) if self.match_score else None,
            'skill_match_score': float(self.skill_match_score) if self.skill_match_score else None,
            'education_match_score': float(self.education_match_score) if self.education_match_score else None,
            'location_match_score': float(self.location_match_score) if self.location_match_score else None,
            'experience_match_score': float(self.experience_match_score) if self.experience_match_score else None,
            'policy_boost_score': float(self.policy_boost_score) if self.policy_boost_score else None,
            'matching_algorithm_version': self.matching_algorithm_version,
            'matching_reasoning': self.matching_reasoning,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'candidate': self.candidate.to_dict() if self.candidate else None,
            'internship': self.internship.to_dict() if self.internship else None
        }
    
    def get_detailed_scores(self):
        """Get detailed breakdown of matching scores"""
        return {
            'overall': float(self.match_score) if self.match_score else 0,
            'skills': float(self.skill_match_score) if self.skill_match_score else 0,
            'education': float(self.education_match_score) if self.education_match_score else 0,
            'location': float(self.location_match_score) if self.location_match_score else 0,
            'experience': float(self.experience_match_score) if self.experience_match_score else 0,
            'policy_boost': float(self.policy_boost_score) if self.policy_boost_score else 0
        }
    
    def get_match_quality(self):
        """Get match quality category"""
        score = float(self.match_score) if self.match_score else 0
        if score >= 80:
            return 'excellent'
        elif score >= 60:
            return 'good'
        elif score >= 40:
            return 'fair'
        else:
            return 'poor'
    
    def is_high_quality_match(self):
        """Check if this is a high-quality match"""
        return float(self.match_score) >= 70 if self.match_score else False
