"""
Policy configuration model for PMIS Matchmaking System
"""

from app import db
from datetime import datetime
import uuid

class PolicyConfiguration(db.Model):
    """Policy configuration model for quota management and affirmative action"""
    __tablename__ = 'policy_configurations'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    policy_name = db.Column(db.String(100), nullable=False)
    policy_type = db.Column(db.String(50), nullable=False)  # quota, boost, constraint
    target_category = db.Column(db.String(50))  # social_category, gender, district_category
    target_value = db.Column(db.String(100))
    min_percentage = db.Column(db.Numeric(5, 2))
    max_percentage = db.Column(db.Numeric(5, 2))
    boost_multiplier = db.Column(db.Numeric(3, 2), default=1.0)
    is_active = db.Column(db.Boolean, default=True)
    effective_from = db.Column(db.Date)
    effective_until = db.Column(db.Date)
    created_by = db.Column(db.String(36), db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    quota_tracking = db.relationship('QuotaTracking', backref='policy', lazy='dynamic', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<PolicyConfiguration {self.policy_name}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'policy_name': self.policy_name,
            'policy_type': self.policy_type,
            'target_category': self.target_category,
            'target_value': self.target_value,
            'min_percentage': float(self.min_percentage) if self.min_percentage else None,
            'max_percentage': float(self.max_percentage) if self.max_percentage else None,
            'boost_multiplier': float(self.boost_multiplier) if self.boost_multiplier else 1.0,
            'is_active': self.is_active,
            'effective_from': self.effective_from.isoformat() if self.effective_from else None,
            'effective_until': self.effective_until.isoformat() if self.effective_until else None,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def is_effective(self):
        """Check if policy is currently effective"""
        if not self.is_active:
            return False
        
        today = datetime.utcnow().date()
        
        if self.effective_from and today < self.effective_from:
            return False
        
        if self.effective_until and today > self.effective_until:
            return False
        
        return True
    
    def get_quota_status(self):
        """Get current quota status for this policy"""
        if self.policy_type != 'quota':
            return None
        
        quota_tracking = self.quota_tracking.first()
        if quota_tracking:
            return {
                'current_count': quota_tracking.current_count,
                'target_count': quota_tracking.target_count,
                'percentage_achieved': float(quota_tracking.percentage_achieved) if quota_tracking.percentage_achieved else 0
            }
        return None

class QuotaTracking(db.Model):
    """Quota tracking model"""
    __tablename__ = 'quota_tracking'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    policy_id = db.Column(db.String(36), db.ForeignKey('policy_configurations.id'), nullable=False)
    category_value = db.Column(db.String(100), nullable=False)
    current_count = db.Column(db.Integer, default=0)
    target_count = db.Column(db.Integer, nullable=False)
    percentage_achieved = db.Column(db.Numeric(5, 2), default=0)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<QuotaTracking {self.category_value}: {self.current_count}/{self.target_count}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'policy_id': self.policy_id,
            'category_value': self.category_value,
            'current_count': self.current_count,
            'target_count': self.target_count,
            'percentage_achieved': float(self.percentage_achieved) if self.percentage_achieved else 0,
            'last_updated': self.last_updated.isoformat() if self.last_updated else None
        }
    
    def increment_count(self):
        """Increment current count and update percentage"""
        self.current_count += 1
        self.percentage_achieved = (self.current_count / self.target_count) * 100
        self.last_updated = datetime.utcnow()
        db.session.commit()
    
    def decrement_count(self):
        """Decrement current count and update percentage"""
        if self.current_count > 0:
            self.current_count -= 1
            self.percentage_achieved = (self.current_count / self.target_count) * 100
            self.last_updated = datetime.utcnow()
            db.session.commit()
    
    def is_quota_met(self):
        """Check if quota is met"""
        return self.current_count >= self.target_count
    
    def is_quota_exceeded(self):
        """Check if quota is exceeded"""
        return self.current_count > self.target_count
