"""
Internship posting model for PMIS Matchmaking System
"""

from app import db
from datetime import datetime
import uuid

class InternshipPosting(db.Model):
    """Internship posting model"""
    __tablename__ = 'internship_postings'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = db.Column(db.String(36), db.ForeignKey('company_profiles.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    department = db.Column(db.String(100))
    location = db.Column(db.String(200), nullable=False, index=True)
    is_remote = db.Column(db.Boolean, default=False)
    duration_weeks = db.Column(db.Integer, nullable=False)
    stipend_amount = db.Column(db.Numeric(10, 2))
    stipend_currency = db.Column(db.String(3), default='INR')
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    application_deadline = db.Column(db.Date)
    max_applications = db.Column(db.Integer)
    current_applications = db.Column(db.Integer, default=0)
    required_skills = db.Column(db.ARRAY(db.String))  # Array of required skills
    preferred_qualifications = db.Column(db.Text)
    responsibilities = db.Column(db.ARRAY(db.Text))  # Array of responsibilities
    benefits = db.Column(db.ARRAY(db.Text))  # Array of benefits
    status = db.Column(db.Enum('active', 'paused', 'closed', 'completed', name='internship_status'), default='active', index=True)
    is_featured = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    applications = db.relationship('Application', backref='internship', lazy='dynamic', cascade='all, delete-orphan')
    matching_results = db.relationship('MatchingResult', backref='internship', lazy='dynamic', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<InternshipPosting {self.title}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'company_id': self.company_id,
            'title': self.title,
            'description': self.description,
            'department': self.department,
            'location': self.location,
            'is_remote': self.is_remote,
            'duration_weeks': self.duration_weeks,
            'stipend_amount': float(self.stipend_amount) if self.stipend_amount else None,
            'stipend_currency': self.stipend_currency,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'application_deadline': self.application_deadline.isoformat() if self.application_deadline else None,
            'max_applications': self.max_applications,
            'current_applications': self.current_applications,
            'required_skills': self.required_skills,
            'preferred_qualifications': self.preferred_qualifications,
            'responsibilities': self.responsibilities,
            'benefits': self.benefits,
            'status': self.status,
            'is_featured': self.is_featured,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'company': self.company.to_dict() if self.company else None
        }
    
    def is_application_open(self):
        """Check if applications are still open"""
        if self.status != 'active':
            return False
        if self.application_deadline:
            return datetime.utcnow().date() <= self.application_deadline
        return True
    
    def can_accept_applications(self):
        """Check if internship can accept more applications"""
        if not self.is_application_open():
            return False
        if self.max_applications:
            return self.current_applications < self.max_applications
        return True
    
    def increment_application_count(self):
        """Increment application count"""
        self.current_applications += 1
        db.session.commit()
    
    def decrement_application_count(self):
        """Decrement application count"""
        if self.current_applications > 0:
            self.current_applications -= 1
            db.session.commit()
    
    def get_application_stats(self):
        """Get application statistics"""
        total_applications = self.applications.count()
        submitted_applications = self.applications.filter_by(status='submitted').count()
        shortlisted_applications = self.applications.filter_by(is_shortlisted=True).count()
        selected_applications = self.applications.filter_by(status='selected').count()
        
        return {
            'total': total_applications,
            'submitted': submitted_applications,
            'shortlisted': shortlisted_applications,
            'selected': selected_applications
        }
