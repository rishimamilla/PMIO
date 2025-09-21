"""
AI/ML Matching Engine for PMIS Matchmaking System
"""

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler
from app import db
from app.models.candidate_profile import CandidateProfile, CandidateSkill, EducationalQualification, WorkExperience
from app.models.internship_posting import InternshipPosting
from app.models.matching_result import MatchingResult
from app.models.policy_configuration import PolicyConfiguration
from datetime import datetime
import logging
import re
from typing import List, Dict, Tuple
import json

class MatchingEngine:
    """AI/ML powered matching engine for candidate-internship matching"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2)
        )
        self.scaler = StandardScaler()
        self.algorithm_version = "v1.0.0"
        
    def calculate_skill_match_score(self, candidate_skills: List[Dict], required_skills: List[str]) -> float:
        """Calculate skill matching score using TF-IDF and cosine similarity"""
        try:
            if not candidate_skills or not required_skills:
                return 0.0
            
            # Prepare candidate skills text
            candidate_skill_text = []
            for skill in candidate_skills:
                skill_name = skill.get('skill_name', '').lower()
                proficiency = skill.get('proficiency_level', 1)
                experience = skill.get('years_of_experience', 0)
                
                # Weight skills by proficiency and experience
                weighted_skill = f"{skill_name} " * (proficiency + int(experience))
                candidate_skill_text.append(weighted_skill.strip())
            
            candidate_text = " ".join(candidate_skill_text)
            required_text = " ".join([skill.lower() for skill in required_skills])
            
            # Calculate TF-IDF similarity
            texts = [candidate_text, required_text]
            tfidf_matrix = self.vectorizer.fit_transform(texts)
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            
            return min(similarity * 100, 100.0)
            
        except Exception as e:
            logging.error(f"Error calculating skill match score: {str(e)}")
            return 0.0
    
    def calculate_education_match_score(self, candidate_education: List[Dict], preferred_qualifications: str) -> float:
        """Calculate education matching score"""
        try:
            if not candidate_education or not preferred_qualifications:
                return 50.0  # Default neutral score
            
            # Get highest education level
            highest_education = self._get_highest_education(candidate_education)
            if not highest_education:
                return 30.0
            
            # Education level scoring
            education_scores = {
                'phd': 100,
                'master': 90,
                'bachelor': 80,
                'diploma': 60,
                'certificate': 40
            }
            
            base_score = 0
            degree_type = highest_education.get('degree_type', '').lower()
            
            for level, score in education_scores.items():
                if level in degree_type:
                    base_score = score
                    break
            
            # Field of study matching
            field_match_score = 0
            candidate_field = highest_education.get('field_of_study', '').lower()
            preferred_lower = preferred_qualifications.lower()
            
            if candidate_field in preferred_lower:
                field_match_score = 20
            
            return min(base_score + field_match_score, 100.0)
            
        except Exception as e:
            logging.error(f"Error calculating education match score: {str(e)}")
            return 50.0
    
    def calculate_location_match_score(self, candidate_locations: List[str], internship_location: str, is_remote: bool) -> float:
        """Calculate location matching score"""
        try:
            if is_remote:
                return 100.0  # Perfect match for remote internships
            
            if not candidate_locations or not internship_location:
                return 50.0
            
            internship_location_lower = internship_location.lower()
            
            # Exact match
            for location in candidate_locations:
                if location.lower() == internship_location_lower:
                    return 100.0
            
            # Partial match (city/state)
            for location in candidate_locations:
                location_parts = location.lower().split()
                internship_parts = internship_location_lower.split()
                
                for part in location_parts:
                    if part in internship_parts:
                        return 80.0
            
            # Same state match
            for location in candidate_locations:
                if self._extract_state(location) == self._extract_state(internship_location):
                    return 60.0
            
            return 30.0  # Different location penalty
            
        except Exception as e:
            logging.error(f"Error calculating location match score: {str(e)}")
            return 50.0
    
    def calculate_experience_match_score(self, candidate_experience: List[Dict], internship_requirements: str) -> float:
        """Calculate experience matching score"""
        try:
            if not candidate_experience:
                return 40.0  # No experience penalty
            
            # Calculate total years of experience
            total_experience = 0
            for exp in candidate_experience:
                if exp.get('is_current', False):
                    # Current job - calculate from start date
                    start_date = exp.get('start_date')
                    if start_date:
                        from datetime import datetime
                        if isinstance(start_date, str):
                            start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
                        years = (datetime.now().date() - start_date).days / 365.25
                        total_experience += years
                else:
                    # Past job - use provided duration or calculate
                    start_date = exp.get('start_date')
                    end_date = exp.get('end_date')
                    if start_date and end_date:
                        if isinstance(start_date, str):
                            start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
                        if isinstance(end_date, str):
                            end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
                        years = (end_date - start_date).days / 365.25
                        total_experience += years
            
            # Experience scoring based on internship requirements
            if 'fresher' in internship_requirements.lower() or 'no experience' in internship_requirements.lower():
                return 100.0 if total_experience < 1 else 80.0
            elif '1-2 years' in internship_requirements.lower():
                return 100.0 if 1 <= total_experience <= 2 else 70.0
            elif '2-3 years' in internship_requirements.lower():
                return 100.0 if 2 <= total_experience <= 3 else 70.0
            elif '3+' in internship_requirements.lower() or 'senior' in internship_requirements.lower():
                return 100.0 if total_experience >= 3 else 60.0
            else:
                # General scoring
                if total_experience >= 3:
                    return 90.0
                elif total_experience >= 1:
                    return 80.0
                else:
                    return 70.0
                    
        except Exception as e:
            logging.error(f"Error calculating experience match score: {str(e)}")
            return 50.0
    
    def calculate_policy_boost_score(self, candidate_profile: Dict, active_policies: List[Dict]) -> float:
        """Calculate policy-based boost score for affirmative action"""
        try:
            boost_score = 0.0
            
            for policy in active_policies:
                if not policy.get('is_active', False):
                    continue
                
                policy_type = policy.get('policy_type')
                target_category = policy.get('target_category')
                target_value = policy.get('target_value')
                boost_multiplier = float(policy.get('boost_multiplier', 1.0))
                
                if policy_type == 'boost':
                    if target_category == 'social_category' and candidate_profile.get('social_category') == target_value:
                        boost_score += 10.0 * boost_multiplier
                    elif target_category == 'gender' and candidate_profile.get('gender') == target_value:
                        boost_score += 5.0 * boost_multiplier
                    elif target_category == 'district_category' and candidate_profile.get('district_category') == target_value:
                        boost_score += 8.0 * boost_multiplier
            
            return min(boost_score, 30.0)  # Cap at 30 points
            
        except Exception as e:
            logging.error(f"Error calculating policy boost score: {str(e)}")
            return 0.0
    
    def calculate_overall_match_score(self, skill_score: float, education_score: float, 
                                    location_score: float, experience_score: float, 
                                    policy_boost: float) -> float:
        """Calculate weighted overall match score"""
        try:
            # Weighted scoring
            weights = {
                'skills': 0.35,
                'education': 0.25,
                'location': 0.20,
                'experience': 0.15,
                'policy_boost': 0.05
            }
            
            overall_score = (
                skill_score * weights['skills'] +
                education_score * weights['education'] +
                location_score * weights['location'] +
                experience_score * weights['experience'] +
                policy_boost * weights['policy_boost']
            )
            
            return min(overall_score, 100.0)
            
        except Exception as e:
            logging.error(f"Error calculating overall match score: {str(e)}")
            return 0.0
    
    def generate_matching_reasoning(self, skill_score: float, education_score: float,
                                  location_score: float, experience_score: float,
                                  policy_boost: float, candidate_profile: Dict,
                                  internship: Dict) -> str:
        """Generate explainable AI reasoning for the match"""
        try:
            reasoning_parts = []
            
            # Skill reasoning
            if skill_score >= 80:
                reasoning_parts.append("Excellent skill alignment with required competencies")
            elif skill_score >= 60:
                reasoning_parts.append("Good skill match with most required competencies")
            elif skill_score >= 40:
                reasoning_parts.append("Moderate skill alignment, some gaps in required skills")
            else:
                reasoning_parts.append("Limited skill alignment with required competencies")
            
            # Education reasoning
            if education_score >= 80:
                reasoning_parts.append("Strong educational background matches requirements")
            elif education_score >= 60:
                reasoning_parts.append("Educational qualifications meet basic requirements")
            else:
                reasoning_parts.append("Educational background may need additional consideration")
            
            # Location reasoning
            if location_score >= 80:
                reasoning_parts.append("Location preferences align well with internship location")
            elif location_score >= 60:
                reasoning_parts.append("Location compatibility is acceptable")
            else:
                reasoning_parts.append("Location mismatch may require relocation consideration")
            
            # Experience reasoning
            if experience_score >= 80:
                reasoning_parts.append("Experience level matches internship requirements")
            elif experience_score >= 60:
                reasoning_parts.append("Experience level is suitable for the role")
            else:
                reasoning_parts.append("Experience level may be below or above requirements")
            
            # Policy reasoning
            if policy_boost > 0:
                reasoning_parts.append("Policy-based boost applied for diversity and inclusion")
            
            return ". ".join(reasoning_parts) + "."
            
        except Exception as e:
            logging.error(f"Error generating matching reasoning: {str(e)}")
            return "Matching score calculated based on multiple factors including skills, education, location, and experience."
    
    def match_candidate_to_internship(self, candidate_id: str, internship_id: str) -> Dict:
        """Match a single candidate to a single internship"""
        try:
            # Get candidate data
            candidate = CandidateProfile.query.get(candidate_id)
            if not candidate:
                return {'error': 'Candidate not found'}
            
            # Get internship data
            internship = InternshipPosting.query.get(internship_id)
            if not internship:
                return {'error': 'Internship not found'}
            
            # Get candidate skills
            candidate_skills = [skill.to_dict() for skill in candidate.skills]
            
            # Get candidate education
            candidate_education = [edu.to_dict() for edu in candidate.educational_qualifications]
            
            # Get candidate experience
            candidate_experience = [exp.to_dict() for exp in candidate.work_experience]
            
            # Get active policies
            active_policies = PolicyConfiguration.query.filter_by(is_active=True).all()
            policies_data = [policy.to_dict() for policy in active_policies]
            
            # Calculate individual scores
            skill_score = self.calculate_skill_match_score(
                candidate_skills, 
                internship.required_skills or []
            )
            
            education_score = self.calculate_education_match_score(
                candidate_education,
                internship.preferred_qualifications or ""
            )
            
            location_score = self.calculate_location_match_score(
                candidate.preferred_locations or [],
                internship.location,
                internship.is_remote
            )
            
            experience_score = self.calculate_experience_match_score(
                candidate_experience,
                internship.preferred_qualifications or ""
            )
            
            policy_boost = self.calculate_policy_boost_score(
                candidate.to_dict(),
                policies_data
            )
            
            # Calculate overall score
            overall_score = self.calculate_overall_match_score(
                skill_score, education_score, location_score, 
                experience_score, policy_boost
            )
            
            # Generate reasoning
            reasoning = self.generate_matching_reasoning(
                skill_score, education_score, location_score,
                experience_score, policy_boost, candidate.to_dict(),
                internship.to_dict()
            )
            
            return {
                'candidate_id': candidate_id,
                'internship_id': internship_id,
                'match_score': round(overall_score, 2),
                'skill_match_score': round(skill_score, 2),
                'education_match_score': round(education_score, 2),
                'location_match_score': round(location_score, 2),
                'experience_match_score': round(experience_score, 2),
                'policy_boost_score': round(policy_boost, 2),
                'matching_reasoning': reasoning,
                'algorithm_version': self.algorithm_version
            }
            
        except Exception as e:
            logging.error(f"Error in candidate-internship matching: {str(e)}")
            return {'error': 'Matching failed'}
    
    def batch_match_candidates_to_internship(self, internship_id: str, limit: int = 50) -> List[Dict]:
        """Match multiple candidates to a single internship"""
        try:
            # Get internship
            internship = InternshipPosting.query.get(internship_id)
            if not internship:
                return []
            
            # Get available candidates
            candidates = CandidateProfile.query.filter_by(is_available=True).limit(limit).all()
            
            matches = []
            for candidate in candidates:
                match_result = self.match_candidate_to_internship(candidate.id, internship_id)
                if 'error' not in match_result:
                    matches.append(match_result)
            
            # Sort by match score
            matches.sort(key=lambda x: x['match_score'], reverse=True)
            
            return matches
            
        except Exception as e:
            logging.error(f"Error in batch matching: {str(e)}")
            return []
    
    def batch_match_candidate_to_internships(self, candidate_id: str, limit: int = 20) -> List[Dict]:
        """Match a single candidate to multiple internships"""
        try:
            # Get candidate
            candidate = CandidateProfile.query.get(candidate_id)
            if not candidate:
                return []
            
            # Get active internships
            internships = InternshipPosting.query.filter_by(status='active').limit(limit).all()
            
            matches = []
            for internship in internships:
                match_result = self.match_candidate_to_internship(candidate_id, internship.id)
                if 'error' not in match_result:
                    matches.append(match_result)
            
            # Sort by match score
            matches.sort(key=lambda x: x['match_score'], reverse=True)
            
            return matches
            
        except Exception as e:
            logging.error(f"Error in candidate batch matching: {str(e)}")
            return []
    
    def _get_highest_education(self, education_list: List[Dict]) -> Dict:
        """Get highest education qualification"""
        if not education_list:
            return None
        
        education_levels = {
            'phd': 5,
            'master': 4,
            'bachelor': 3,
            'diploma': 2,
            'certificate': 1
        }
        
        highest = None
        highest_level = 0
        
        for education in education_list:
            degree_type = education.get('degree_type', '').lower()
            level = 0
            
            for level_name, level_value in education_levels.items():
                if level_name in degree_type:
                    level = level_value
                    break
            
            if level > highest_level:
                highest_level = level
                highest = education
        
        return highest
    
    def _extract_state(self, location: str) -> str:
        """Extract state from location string"""
        # Simple state extraction - can be improved with proper geocoding
        indian_states = [
            'andhra pradesh', 'arunachal pradesh', 'assam', 'bihar', 'chhattisgarh',
            'goa', 'gujarat', 'haryana', 'himachal pradesh', 'jharkhand', 'karnataka',
            'kerala', 'madhya pradesh', 'maharashtra', 'manipur', 'meghalaya',
            'mizoram', 'nagaland', 'odisha', 'punjab', 'rajasthan', 'sikkim',
            'tamil nadu', 'telangana', 'tripura', 'uttar pradesh', 'uttarakhand',
            'west bengal', 'delhi', 'chandigarh', 'puducherry'
        ]
        
        location_lower = location.lower()
        for state in indian_states:
            if state in location_lower:
                return state
        
        return location
