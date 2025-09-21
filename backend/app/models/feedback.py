"""
Feedback model for PMIS Matchmaking System
"""

from app import db
from datetime import datetime
import uuid

class Feedback(db.Model):
    """Feedback model for application feedback and ratings"""
    __tablename__ = 'feedback'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    application_id = db.Column(db.String(36), db.ForeignKey('applications.id'), nullable=False)
    candidate_rating = db.Column(db.Integer)  # 1-5 scale
    candidate_feedback = db.Column(db.Text)
    company_rating = db.Column(db.Integer)  # 1-5 scale
    company_feedback = db.Column(db.Text)
    overall_satisfaction = db.Column(db.Integer)  # 1-5 scale
    would_recommend = db.Column(db.Boolean)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Feedback for Application {self.application_id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'application_id': self.application_id,
            'candidate_rating': self.candidate_rating,
            'candidate_feedback': self.candidate_feedback,
            'company_rating': self.company_rating,
            'company_feedback': self.company_feedback,
            'overall_satisfaction': self.overall_satisfaction,
            'would_recommend': self.would_recommend,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def get_average_rating(self):
        """Get average rating from candidate and company"""
        ratings = [r for r in [self.candidate_rating, self.company_rating] if r is not None]
        if ratings:
            return sum(ratings) / len(ratings)
        return None
    
    def is_complete(self):
        """Check if feedback is complete"""
        return all([
            self.candidate_rating is not None,
            self.company_rating is not None,
            self.overall_satisfaction is not None,
            self.would_recommend is not None
        ])
