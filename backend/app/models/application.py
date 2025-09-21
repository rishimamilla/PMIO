"""
Application model for PMIS Matchmaking System
"""

from app import db
from datetime import datetime
import uuid

class Application(db.Model):
    """Application model"""
    __tablename__ = 'applications'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    candidate_id = db.Column(db.String(36), db.ForeignKey('candidate_profiles.id'), nullable=False)
    internship_id = db.Column(db.String(36), db.ForeignKey('internship_postings.id'), nullable=False)
    status = db.Column(db.Enum('draft', 'submitted', 'under_review', 'shortlisted', 'selected', 'rejected', 'withdrawn', name='application_status'), default='draft', index=True)
    cover_letter = db.Column(db.Text)
    resume_url = db.Column(db.Text)
    portfolio_url = db.Column(db.Text)
    additional_documents = db.Column(db.ARRAY(db.String))  # Array of document URLs
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    reviewed_at = db.Column(db.DateTime)
    reviewed_by = db.Column(db.String(36), db.ForeignKey('users.id'))
    review_notes = db.Column(db.Text)
    match_score = db.Column(db.Numeric(5, 2))  # AI-generated matching score
    is_shortlisted = db.Column(db.Boolean, default=False)
    shortlisted_at = db.Column(db.DateTime)
    
    # Relationships
    feedback = db.relationship('Feedback', backref='application', uselist=False, cascade='all, delete-orphan')
    
    # Unique constraint
    __table_args__ = (db.UniqueConstraint('candidate_id', 'internship_id', name='unique_candidate_internship'),)
    
    def __repr__(self):
        return f'<Application {self.candidate_id} -> {self.internship_id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'candidate_id': self.candidate_id,
            'internship_id': self.internship_id,
            'status': self.status,
            'cover_letter': self.cover_letter,
            'resume_url': self.resume_url,
            'portfolio_url': self.portfolio_url,
            'additional_documents': self.additional_documents,
            'applied_at': self.applied_at.isoformat() if self.applied_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'reviewed_at': self.reviewed_at.isoformat() if self.reviewed_at else None,
            'reviewed_by': self.reviewed_by,
            'review_notes': self.review_notes,
            'match_score': float(self.match_score) if self.match_score else None,
            'is_shortlisted': self.is_shortlisted,
            'shortlisted_at': self.shortlisted_at.isoformat() if self.shortlisted_at else None,
            'candidate': self.candidate.to_dict() if self.candidate else None,
            'internship': self.internship.to_dict() if self.internship else None
        }
    
    def submit(self):
        """Submit the application"""
        if self.status == 'draft':
            self.status = 'submitted'
            self.applied_at = datetime.utcnow()
            # Increment application count on internship
            self.internship.increment_application_count()
            db.session.commit()
    
    def withdraw(self):
        """Withdraw the application"""
        if self.status in ['submitted', 'under_review', 'shortlisted']:
            self.status = 'withdrawn'
            # Decrement application count on internship
            self.internship.decrement_application_count()
            db.session.commit()
    
    def shortlist(self, reviewed_by_user_id, notes=None):
        """Shortlist the application"""
        if self.status in ['submitted', 'under_review']:
            self.status = 'shortlisted'
            self.is_shortlisted = True
            self.shortlisted_at = datetime.utcnow()
            self.reviewed_by = reviewed_by_user_id
            self.review_notes = notes
            db.session.commit()
    
    def select(self, reviewed_by_user_id, notes=None):
        """Select the application"""
        if self.status in ['submitted', 'under_review', 'shortlisted']:
            self.status = 'selected'
            self.reviewed_by = reviewed_by_user_id
            self.review_notes = notes
            db.session.commit()
    
    def reject(self, reviewed_by_user_id, notes=None):
        """Reject the application"""
        if self.status in ['submitted', 'under_review', 'shortlisted']:
            self.status = 'rejected'
            self.reviewed_by = reviewed_by_user_id
            self.review_notes = notes
            db.session.commit()
    
    def is_editable(self):
        """Check if application can be edited"""
        return self.status in ['draft', 'submitted']
    
    def get_status_display(self):
        """Get human-readable status"""
        status_map = {
            'draft': 'Draft',
            'submitted': 'Submitted',
            'under_review': 'Under Review',
            'shortlisted': 'Shortlisted',
            'selected': 'Selected',
            'rejected': 'Rejected',
            'withdrawn': 'Withdrawn'
        }
        return status_map.get(self.status, self.status)
