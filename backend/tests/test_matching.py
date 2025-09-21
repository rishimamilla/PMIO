"""
Matching engine tests for PMIS Matchmaking System
"""

import pytest
import json
from app import create_app, db
from app.models.user import User
from app.models.candidate_profile import CandidateProfile, CandidateSkill, EducationalQualification
from app.models.company_profile import CompanyProfile
from app.models.internship_posting import InternshipPosting
from app.models.policy_configuration import PolicyConfiguration
from app.ml.matching_engine import MatchingEngine
from app.policy.fairness_engine import FairnessEngine

@pytest.fixture
def app():
    """Create test application"""
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['WTF_CSRF_ENABLED'] = False
    
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def matching_engine():
    """Create matching engine instance"""
    return MatchingEngine()

@pytest.fixture
def fairness_engine():
    """Create fairness engine instance"""
    return FairnessEngine()

@pytest.fixture
def sample_candidate(app):
    """Create sample candidate for testing"""
    with app.app_context():
        # Create user
        user = User(
            email='candidate@test.com',
            password_hash='hashed_password',
            role='candidate'
        )
        db.session.add(user)
        db.session.commit()
        
        # Create candidate profile
        candidate = CandidateProfile(
            user_id=user.id,
            first_name='John',
            last_name='Doe',
            social_category='general',
            gender='male',
            district_category='urban',
            preferred_locations=['Mumbai', 'Delhi']
        )
        db.session.add(candidate)
        db.session.commit()
        
        # Add skills
        skill1 = CandidateSkill(
            candidate_id=candidate.id,
            skill_name='Python',
            proficiency_level=4,
            years_of_experience=2.0
        )
        skill2 = CandidateSkill(
            candidate_id=candidate.id,
            skill_name='Machine Learning',
            proficiency_level=3,
            years_of_experience=1.0
        )
        db.session.add_all([skill1, skill2])
        
        # Add education
        education = EducationalQualification(
            candidate_id=candidate.id,
            degree_type="Bachelor's",
            field_of_study='Computer Science',
            institution_name='Test University',
            is_completed=True,
            cgpa=8.5
        )
        db.session.add(education)
        db.session.commit()
        
        return candidate

@pytest.fixture
def sample_internship(app):
    """Create sample internship for testing"""
    with app.app_context():
        # Create company user
        company_user = User(
            email='company@test.com',
            password_hash='hashed_password',
            role='company'
        )
        db.session.add(company_user)
        db.session.commit()
        
        # Create company profile
        company = CompanyProfile(
            user_id=company_user.id,
            company_name='Test Company',
            industry='Technology'
        )
        db.session.add(company)
        db.session.commit()
        
        # Create internship
        internship = InternshipPosting(
            company_id=company.id,
            title='Data Science Intern',
            description='Work on machine learning projects',
            location='Mumbai',
            duration_weeks=12,
            stipend_amount=15000,
            required_skills=['Python', 'Machine Learning', 'Data Analysis'],
            preferred_qualifications='Bachelor in Computer Science or related field'
        )
        db.session.add(internship)
        db.session.commit()
        
        return internship

@pytest.fixture
def sample_policies(app):
    """Create sample policies for testing"""
    with app.app_context():
        # SC quota policy
        sc_policy = PolicyConfiguration(
            policy_name='SC Quota',
            policy_type='quota',
            target_category='social_category',
            target_value='sc',
            min_percentage=15.0,
            max_percentage=20.0,
            is_active=True
        )
        
        # Rural boost policy
        rural_boost = PolicyConfiguration(
            policy_name='Rural Area Boost',
            policy_type='boost',
            target_category='district_category',
            target_value='rural',
            boost_multiplier=1.2,
            is_active=True
        )
        
        db.session.add_all([sc_policy, rural_boost])
        db.session.commit()
        
        return [sc_policy, rural_boost]

def test_skill_match_score(matching_engine):
    """Test skill matching score calculation"""
    candidate_skills = [
        {'skill_name': 'Python', 'proficiency_level': 4, 'years_of_experience': 2.0},
        {'skill_name': 'Machine Learning', 'proficiency_level': 3, 'years_of_experience': 1.0}
    ]
    required_skills = ['Python', 'Machine Learning', 'Data Analysis']
    
    score = matching_engine.calculate_skill_match_score(candidate_skills, required_skills)
    
    assert 0 <= score <= 100
    assert score > 0  # Should have some match

def test_education_match_score(matching_engine):
    """Test education matching score calculation"""
    candidate_education = [
        {
            'degree_type': "Bachelor's",
            'field_of_study': 'Computer Science',
            'is_completed': True,
            'cgpa': 8.5
        }
    ]
    preferred_qualifications = 'Bachelor in Computer Science or related field'
    
    score = matching_engine.calculate_education_match_score(candidate_education, preferred_qualifications)
    
    assert 0 <= score <= 100
    assert score > 50  # Should be a good match

def test_location_match_score(matching_engine):
    """Test location matching score calculation"""
    candidate_locations = ['Mumbai', 'Delhi']
    internship_location = 'Mumbai'
    is_remote = False
    
    score = matching_engine.calculate_location_match_score(candidate_locations, internship_location, is_remote)
    
    assert score == 100.0  # Exact match
    
    # Test remote internship
    score_remote = matching_engine.calculate_location_match_score(candidate_locations, 'Bangalore', True)
    assert score_remote == 100.0  # Remote should always be 100%

def test_experience_match_score(matching_engine):
    """Test experience matching score calculation"""
    candidate_experience = [
        {
            'company_name': 'Test Corp',
            'position': 'Software Developer',
            'start_date': '2022-01-01',
            'end_date': '2023-01-01',
            'is_current': False
        }
    ]
    internship_requirements = '1-2 years of experience in software development'
    
    score = matching_engine.calculate_experience_match_score(candidate_experience, internship_requirements)
    
    assert 0 <= score <= 100

def test_policy_boost_score(matching_engine, sample_policies):
    """Test policy boost score calculation"""
    candidate_profile = {
        'social_category': 'sc',
        'gender': 'female',
        'district_category': 'rural'
    }
    
    policies_data = [policy.to_dict() for policy in sample_policies]
    boost_score = matching_engine.calculate_policy_boost_score(candidate_profile, policies_data)
    
    assert boost_score > 0  # Should get some boost

def test_overall_match_score(matching_engine):
    """Test overall match score calculation"""
    skill_score = 80.0
    education_score = 90.0
    location_score = 100.0
    experience_score = 70.0
    policy_boost = 10.0
    
    overall_score = matching_engine.calculate_overall_match_score(
        skill_score, education_score, location_score, experience_score, policy_boost
    )
    
    assert 0 <= overall_score <= 100
    assert overall_score > 0

def test_match_candidate_to_internship(matching_engine, app, sample_candidate, sample_internship):
    """Test complete candidate-internship matching"""
    with app.app_context():
        result = matching_engine.match_candidate_to_internship(
            sample_candidate.id, 
            sample_internship.id
        )
        
        assert 'error' not in result
        assert 'match_score' in result
        assert 'skill_match_score' in result
        assert 'education_match_score' in result
        assert 'location_match_score' in result
        assert 'experience_match_score' in result
        assert 'policy_boost_score' in result
        assert 'matching_reasoning' in result
        
        assert 0 <= result['match_score'] <= 100

def test_fairness_engine_get_active_policies(fairness_engine, app, sample_policies):
    """Test getting active policies"""
    with app.app_context():
        policies = fairness_engine.get_active_policies()
        
        assert len(policies) == 2
        assert all(policy['is_active'] for policy in policies)

def test_fairness_engine_apply_policy_boost(fairness_engine, app, sample_policies):
    """Test applying policy boost"""
    with app.app_context():
        candidate_profile = {
            'social_category': 'sc',
            'gender': 'female',
            'district_category': 'rural'
        }
        
        original_score = 70.0
        boosted_score, reason = fairness_engine.apply_policy_boost(candidate_profile, original_score)
        
        assert boosted_score >= original_score
        assert len(reason) > 0

def test_fairness_engine_check_quota_constraints(fairness_engine, app, sample_policies):
    """Test quota constraint checking"""
    with app.app_context():
        candidate_profile = {
            'social_category': 'sc',
            'gender': 'female',
            'district_category': 'urban'
        }
        
        can_select, reason = fairness_engine.check_quota_constraints(candidate_profile, 'test_internship_id')
        
        assert isinstance(can_select, bool)
        assert len(reason) > 0

def test_fairness_engine_generate_fairness_report(fairness_engine, app, sample_policies):
    """Test fairness report generation"""
    with app.app_context():
        report = fairness_engine.generate_fairness_report()
        
        assert 'report_date' in report
        assert 'algorithm_version' in report
        assert 'quota_summary' in report
        assert 'fairness_score' in report
