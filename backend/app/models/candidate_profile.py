"""
Candidate profile model for PMIS Matchmaking System
"""

from app import db
from datetime import datetime
import uuid

class CandidateProfile(db.Model):
    """Candidate profile model"""
    __tablename__ = 'candidate_profiles'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(15))
    date_of_birth = db.Column(db.Date)
    gender = db.Column(db.Enum('male', 'female', 'other', 'prefer_not_to_say', name='gender'))
    social_category = db.Column(db.Enum('general', 'obc', 'sc', 'st', 'ews', name='social_category'), index=True)
    district_category = db.Column(db.Enum('rural', 'urban', 'semi_urban', name='district_category'), index=True)
    state = db.Column(db.String(100))
    district = db.Column(db.String(100))
    pincode = db.Column(db.String(10))
    aadhaar_number = db.Column(db.String(12), unique=True)
    pan_number = db.Column(db.String(10), unique=True)
    profile_picture_url = db.Column(db.Text)
    bio = db.Column(db.Text)
    linkedin_url = db.Column(db.Text)
    github_url = db.Column(db.Text)
    portfolio_url = db.Column(db.Text)
    is_available = db.Column(db.Boolean, default=True)
    preferred_locations = db.Column(db.ARRAY(db.String))  # Array of preferred cities
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    educational_qualifications = db.relationship('EducationalQualification', backref='candidate', lazy='dynamic', cascade='all, delete-orphan')
    skills = db.relationship('CandidateSkill', backref='candidate', lazy='dynamic', cascade='all, delete-orphan')
    work_experience = db.relationship('WorkExperience', backref='candidate', lazy='dynamic', cascade='all, delete-orphan')
    applications = db.relationship('Application', backref='candidate', lazy='dynamic', cascade='all, delete-orphan')
    matching_results = db.relationship('MatchingResult', backref='candidate', lazy='dynamic', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<CandidateProfile {self.first_name} {self.last_name}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'phone': self.phone,
            'date_of_birth': self.date_of_birth.isoformat() if self.date_of_birth else None,
            'gender': self.gender,
            'social_category': self.social_category,
            'district_category': self.district_category,
            'state': self.state,
            'district': self.district,
            'pincode': self.pincode,
            'profile_picture_url': self.profile_picture_url,
            'bio': self.bio,
            'linkedin_url': self.linkedin_url,
            'github_url': self.github_url,
            'portfolio_url': self.portfolio_url,
            'is_available': self.is_available,
            'preferred_locations': self.preferred_locations,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def get_skills_list(self):
        """Get list of skills with proficiency levels"""
        return [{'name': skill.skill_name, 'proficiency': skill.proficiency_level, 'experience': skill.years_of_experience} 
                for skill in self.skills]
    
    def get_education_summary(self):
        """Get highest education qualification"""
        qualifications = self.educational_qualifications.filter_by(is_completed=True).all()
        if qualifications:
            # Return the highest qualification
            return max(qualifications, key=lambda x: self._get_education_level(x.degree_type))
        return None
    
    def _get_education_level(self, degree_type):
        """Get education level for sorting"""
        levels = {
            'PhD': 5,
            'Master\'s': 4,
            'Bachelor\'s': 3,
            'Diploma': 2,
            'Certificate': 1
        }
        return levels.get(degree_type, 0)

class EducationalQualification(db.Model):
    """Educational qualification model"""
    __tablename__ = 'educational_qualifications'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    candidate_id = db.Column(db.String(36), db.ForeignKey('candidate_profiles.id'), nullable=False)
    degree_type = db.Column(db.String(100), nullable=False)
    field_of_study = db.Column(db.String(200), nullable=False)
    institution_name = db.Column(db.String(300), nullable=False)
    university_name = db.Column(db.String(300))
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    is_completed = db.Column(db.Boolean, default=False)
    cgpa = db.Column(db.Numeric(3, 2))
    percentage = db.Column(db.Numeric(5, 2))
    is_current = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'degree_type': self.degree_type,
            'field_of_study': self.field_of_study,
            'institution_name': self.institution_name,
            'university_name': self.university_name,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'is_completed': self.is_completed,
            'cgpa': float(self.cgpa) if self.cgpa else None,
            'percentage': float(self.percentage) if self.percentage else None,
            'is_current': self.is_current
        }

class CandidateSkill(db.Model):
    """Candidate skills model"""
    __tablename__ = 'candidate_skills'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    candidate_id = db.Column(db.String(36), db.ForeignKey('candidate_profiles.id'), nullable=False)
    skill_name = db.Column(db.String(100), nullable=False)
    proficiency_level = db.Column(db.Integer)  # 1-5 scale
    years_of_experience = db.Column(db.Numeric(3, 1), default=0)
    is_certified = db.Column(db.Boolean, default=False)
    certification_name = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'skill_name': self.skill_name,
            'proficiency_level': self.proficiency_level,
            'years_of_experience': float(self.years_of_experience) if self.years_of_experience else 0,
            'is_certified': self.is_certified,
            'certification_name': self.certification_name
        }

class WorkExperience(db.Model):
    """Work experience model"""
    __tablename__ = 'work_experience'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    candidate_id = db.Column(db.String(36), db.ForeignKey('candidate_profiles.id'), nullable=False)
    company_name = db.Column(db.String(200), nullable=False)
    position = db.Column(db.String(200), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date)
    is_current = db.Column(db.Boolean, default=False)
    description = db.Column(db.Text)
    location = db.Column(db.String(200))
    employment_type = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'company_name': self.company_name,
            'position': self.position,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'is_current': self.is_current,
            'description': self.description,
            'location': self.location,
            'employment_type': self.employment_type
        }
