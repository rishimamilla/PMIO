-- PM Internship Scheme AI/ML Matchmaking System Database Schema
-- This script creates all necessary tables for the matchmaking system

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create enum types
CREATE TYPE user_role AS ENUM ('candidate', 'company', 'admin', 'ministry_official');
CREATE TYPE application_status AS ENUM ('draft', 'submitted', 'under_review', 'shortlisted', 'selected', 'rejected', 'withdrawn');
CREATE TYPE internship_status AS ENUM ('active', 'paused', 'closed', 'completed');
CREATE TYPE social_category AS ENUM ('general', 'obc', 'sc', 'st', 'ews');
CREATE TYPE gender AS ENUM ('male', 'female', 'other', 'prefer_not_to_say');
CREATE TYPE district_category AS ENUM ('rural', 'urban', 'semi_urban');
CREATE TYPE matching_status AS ENUM ('pending', 'processing', 'completed', 'failed');

-- Users table (unified for candidates, companies, and admins)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role user_role NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    is_verified BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP WITH TIME ZONE,
    failed_login_attempts INTEGER DEFAULT 0,
    locked_until TIMESTAMP WITH TIME ZONE
);

-- Candidate profiles
CREATE TABLE candidate_profiles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    date_of_birth DATE,
    gender gender,
    social_category social_category,
    district_category district_category,
    state VARCHAR(100),
    district VARCHAR(100),
    pincode VARCHAR(10),
    aadhaar_number VARCHAR(12) UNIQUE,
    pan_number VARCHAR(10) UNIQUE,
    profile_picture_url TEXT,
    bio TEXT,
    linkedin_url TEXT,
    github_url TEXT,
    portfolio_url TEXT,
    is_available BOOLEAN DEFAULT TRUE,
    preferred_locations TEXT[], -- Array of preferred cities
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Educational qualifications
CREATE TABLE educational_qualifications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    candidate_id UUID REFERENCES candidate_profiles(id) ON DELETE CASCADE,
    degree_type VARCHAR(100) NOT NULL, -- Bachelor's, Master's, PhD, etc.
    field_of_study VARCHAR(200) NOT NULL,
    institution_name VARCHAR(300) NOT NULL,
    university_name VARCHAR(300),
    start_date DATE,
    end_date DATE,
    is_completed BOOLEAN DEFAULT FALSE,
    cgpa DECIMAL(3,2),
    percentage DECIMAL(5,2),
    is_current BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Skills and competencies
CREATE TABLE candidate_skills (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    candidate_id UUID REFERENCES candidate_profiles(id) ON DELETE CASCADE,
    skill_name VARCHAR(100) NOT NULL,
    proficiency_level INTEGER CHECK (proficiency_level >= 1 AND proficiency_level <= 5), -- 1-5 scale
    years_of_experience DECIMAL(3,1) DEFAULT 0,
    is_certified BOOLEAN DEFAULT FALSE,
    certification_name VARCHAR(200),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Work experience
CREATE TABLE work_experience (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    candidate_id UUID REFERENCES candidate_profiles(id) ON DELETE CASCADE,
    company_name VARCHAR(200) NOT NULL,
    position VARCHAR(200) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE,
    is_current BOOLEAN DEFAULT FALSE,
    description TEXT,
    location VARCHAR(200),
    employment_type VARCHAR(50), -- Full-time, Part-time, Internship, etc.
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Company profiles
CREATE TABLE company_profiles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    company_name VARCHAR(200) NOT NULL,
    industry VARCHAR(100),
    company_size VARCHAR(50), -- Startup, Small, Medium, Large, Enterprise
    website_url TEXT,
    description TEXT,
    logo_url TEXT,
    founded_year INTEGER,
    headquarters_location VARCHAR(200),
    contact_person_name VARCHAR(200),
    contact_person_designation VARCHAR(100),
    contact_person_email VARCHAR(255),
    contact_person_phone VARCHAR(15),
    is_verified BOOLEAN DEFAULT FALSE,
    verification_documents TEXT[], -- Array of document URLs
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Internship postings
CREATE TABLE internship_postings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES company_profiles(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    description TEXT NOT NULL,
    department VARCHAR(100),
    location VARCHAR(200) NOT NULL,
    is_remote BOOLEAN DEFAULT FALSE,
    duration_weeks INTEGER NOT NULL,
    stipend_amount DECIMAL(10,2),
    stipend_currency VARCHAR(3) DEFAULT 'INR',
    start_date DATE,
    end_date DATE,
    application_deadline DATE,
    max_applications INTEGER,
    current_applications INTEGER DEFAULT 0,
    required_skills TEXT[], -- Array of required skills
    preferred_qualifications TEXT,
    responsibilities TEXT[],
    benefits TEXT[],
    status internship_status DEFAULT 'active',
    is_featured BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Applications
CREATE TABLE applications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    candidate_id UUID REFERENCES candidate_profiles(id) ON DELETE CASCADE,
    internship_id UUID REFERENCES internship_postings(id) ON DELETE CASCADE,
    status application_status DEFAULT 'draft',
    cover_letter TEXT,
    resume_url TEXT,
    portfolio_url TEXT,
    additional_documents TEXT[], -- Array of document URLs
    applied_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    reviewed_at TIMESTAMP WITH TIME ZONE,
    reviewed_by UUID REFERENCES users(id),
    review_notes TEXT,
    match_score DECIMAL(5,2), -- AI-generated matching score
    is_shortlisted BOOLEAN DEFAULT FALSE,
    shortlisted_at TIMESTAMP WITH TIME ZONE,
    UNIQUE(candidate_id, internship_id)
);

-- Matching results
CREATE TABLE matching_results (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    candidate_id UUID REFERENCES candidate_profiles(id) ON DELETE CASCADE,
    internship_id UUID REFERENCES internship_postings(id) ON DELETE CASCADE,
    match_score DECIMAL(5,2) NOT NULL,
    skill_match_score DECIMAL(5,2),
    education_match_score DECIMAL(5,2),
    location_match_score DECIMAL(5,2),
    experience_match_score DECIMAL(5,2),
    policy_boost_score DECIMAL(5,2),
    matching_algorithm_version VARCHAR(50),
    matching_reasoning TEXT, -- Explainable AI reasoning
    status matching_status DEFAULT 'pending',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Policy configurations
CREATE TABLE policy_configurations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    policy_name VARCHAR(100) NOT NULL,
    policy_type VARCHAR(50) NOT NULL, -- quota, boost, constraint
    target_category VARCHAR(50), -- social_category, gender, district_category
    target_value VARCHAR(100),
    min_percentage DECIMAL(5,2),
    max_percentage DECIMAL(5,2),
    boost_multiplier DECIMAL(3,2) DEFAULT 1.0,
    is_active BOOLEAN DEFAULT TRUE,
    effective_from DATE,
    effective_until DATE,
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Quota tracking
CREATE TABLE quota_tracking (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    policy_id UUID REFERENCES policy_configurations(id) ON DELETE CASCADE,
    category_value VARCHAR(100) NOT NULL,
    current_count INTEGER DEFAULT 0,
    target_count INTEGER NOT NULL,
    percentage_achieved DECIMAL(5,2) DEFAULT 0,
    last_updated TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Audit logs
CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id),
    action VARCHAR(100) NOT NULL,
    resource_type VARCHAR(50) NOT NULL,
    resource_id UUID,
    old_values JSONB,
    new_values JSONB,
    ip_address INET,
    user_agent TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- System notifications
CREATE TABLE notifications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    message TEXT NOT NULL,
    notification_type VARCHAR(50) NOT NULL, -- info, warning, success, error
    is_read BOOLEAN DEFAULT FALSE,
    read_at TIMESTAMP WITH TIME ZONE,
    action_url TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Feedback and ratings
CREATE TABLE feedback (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    application_id UUID REFERENCES applications(id) ON DELETE CASCADE,
    candidate_rating INTEGER CHECK (candidate_rating >= 1 AND candidate_rating <= 5),
    candidate_feedback TEXT,
    company_rating INTEGER CHECK (company_rating >= 1 AND company_rating <= 5),
    company_feedback TEXT,
    overall_satisfaction INTEGER CHECK (overall_satisfaction >= 1 AND overall_satisfaction <= 5),
    would_recommend BOOLEAN,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better performance
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_role ON users(role);
CREATE INDEX idx_candidate_profiles_user_id ON candidate_profiles(user_id);
CREATE INDEX idx_candidate_profiles_social_category ON candidate_profiles(social_category);
CREATE INDEX idx_candidate_profiles_district_category ON candidate_profiles(district_category);
CREATE INDEX idx_company_profiles_user_id ON company_profiles(user_id);
CREATE INDEX idx_internship_postings_company_id ON internship_postings(company_id);
CREATE INDEX idx_internship_postings_status ON internship_postings(status);
CREATE INDEX idx_internship_postings_location ON internship_postings(location);
CREATE INDEX idx_applications_candidate_id ON applications(candidate_id);
CREATE INDEX idx_applications_internship_id ON applications(internship_id);
CREATE INDEX idx_applications_status ON applications(status);
CREATE INDEX idx_matching_results_candidate_id ON matching_results(candidate_id);
CREATE INDEX idx_matching_results_internship_id ON matching_results(internship_id);
CREATE INDEX idx_matching_results_match_score ON matching_results(match_score);
CREATE INDEX idx_audit_logs_user_id ON audit_logs(user_id);
CREATE INDEX idx_audit_logs_created_at ON audit_logs(created_at);
CREATE INDEX idx_notifications_user_id ON notifications(user_id);
CREATE INDEX idx_notifications_is_read ON notifications(is_read);

-- Create triggers for updated_at timestamps
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_candidate_profiles_updated_at BEFORE UPDATE ON candidate_profiles
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_company_profiles_updated_at BEFORE UPDATE ON company_profiles
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_internship_postings_updated_at BEFORE UPDATE ON internship_postings
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_applications_updated_at BEFORE UPDATE ON applications
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_matching_results_updated_at BEFORE UPDATE ON matching_results
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_policy_configurations_updated_at BEFORE UPDATE ON policy_configurations
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Insert default admin user (password: admin123 - change in production)
INSERT INTO users (email, password_hash, role, is_active, is_verified) 
VALUES ('admin@pmis.gov.in', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8Kz2', 'admin', TRUE, TRUE);

-- Insert default policy configurations
INSERT INTO policy_configurations (policy_name, policy_type, target_category, target_value, min_percentage, max_percentage, boost_multiplier, is_active) VALUES
('SC Quota', 'quota', 'social_category', 'sc', 15.0, 20.0, 1.0, TRUE),
('ST Quota', 'quota', 'social_category', 'st', 7.5, 10.0, 1.0, TRUE),
('OBC Quota', 'quota', 'social_category', 'obc', 27.0, 30.0, 1.0, TRUE),
('EWS Quota', 'quota', 'social_category', 'ews', 10.0, 12.0, 1.0, TRUE),
('Gender Diversity', 'quota', 'gender', 'female', 30.0, 50.0, 1.0, TRUE),
('Rural Area Boost', 'boost', 'district_category', 'rural', 0.0, 100.0, 1.2, TRUE);

