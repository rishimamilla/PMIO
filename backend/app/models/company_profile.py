"""
Company profile model for PMIS Matchmaking System
"""

from app import db
from datetime import datetime
import uuid

class CompanyProfile(db.Model):
    """Company profile model"""
    __tablename__ = 'company_profiles'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    company_name = db.Column(db.String(200), nullable=False)
    industry = db.Column(db.String(100))
    company_size = db.Column(db.String(50))  # Startup, Small, Medium, Large, Enterprise
    website_url = db.Column(db.Text)
    description = db.Column(db.Text)
    logo_url = db.Column(db.Text)
    founded_year = db.Column(db.Integer)
    headquarters_location = db.Column(db.String(200))
    contact_person_name = db.Column(db.String(200))
    contact_person_designation = db.Column(db.String(100))
    contact_person_email = db.Column(db.String(255))
    contact_person_phone = db.Column(db.String(15))
    is_verified = db.Column(db.Boolean, default=False)
    verification_documents = db.Column(db.ARRAY(db.String))  # Array of document URLs
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    internship_postings = db.relationship('InternshipPosting', backref='company', lazy='dynamic', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<CompanyProfile {self.company_name}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'company_name': self.company_name,
            'industry': self.industry,
            'company_size': self.company_size,
            'website_url': self.website_url,
            'description': self.description,
            'logo_url': self.logo_url,
            'founded_year': self.founded_year,
            'headquarters_location': self.headquarters_location,
            'contact_person_name': self.contact_person_name,
            'contact_person_designation': self.contact_person_designation,
            'contact_person_email': self.contact_person_email,
            'contact_person_phone': self.contact_person_phone,
            'is_verified': self.is_verified,
            'verification_documents': self.verification_documents,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def get_active_internships_count(self):
        """Get count of active internship postings"""
        return self.internship_postings.filter_by(status='active').count()
    
    def get_total_applications(self):
        """Get total applications across all internships"""
        total = 0
        for internship in self.internship_postings:
            total += internship.applications.count()
        return total
