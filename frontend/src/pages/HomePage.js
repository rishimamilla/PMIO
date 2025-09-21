import React from 'react';
import { useNavigate } from 'react-router-dom';

const HomePage = () => {
  const navigate = useNavigate();

  const features = [
    {
      icon: '🤖',
      title: 'AI-Powered Matching',
      description: 'Advanced machine learning algorithms match candidates with the most suitable internship opportunities based on skills, preferences, and compatibility.',
      gradient: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'
    },
    {
      icon: '⚖️',
      title: 'Fair & Transparent',
      description: 'Ensures equal opportunities for all candidates with transparent matching criteria and bias-free algorithms.',
      gradient: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)'
    },
    {
      icon: '📊',
      title: 'Real-time Analytics',
      description: 'Comprehensive dashboards and analytics for tracking matching success and system performance.',
      gradient: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)'
    },
    {
      icon: '🔒',
      title: 'Secure & Compliant',
      description: 'Enterprise-grade security with full compliance to government data protection standards.',
      gradient: 'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)'
    },
    {
      icon: '📱',
      title: 'Mobile-First Design',
      description: 'Responsive design that works perfectly on all devices with offline capabilities.',
      gradient: 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)'
    },
    {
      icon: '🌐',
      title: 'Multilingual Support',
      description: 'Support for multiple Indian languages to ensure accessibility for all users.',
      gradient: 'linear-gradient(135deg, #a8edea 0%, #fed6e3 100%)'
    }
  ];

  const stats = [
    { number: '10,000+', label: 'Active Candidates', color: 'var(--primary-500)' },
    { number: '500+', label: 'Partner Companies', color: 'var(--secondary-500)' },
    { number: '95%', label: 'Match Success Rate', color: 'var(--accent-500)' },
    { number: '24/7', label: 'System Availability', color: 'var(--warning-500)' }
  ];

  const testimonials = [
    {
      name: 'Priya Sharma',
      role: 'Computer Science Student',
      content: 'The AI matching system helped me find the perfect internship at a top tech company. The process was seamless and transparent.',
      avatar: '👩‍💻',
      rating: 5
    },
    {
      name: 'Rajesh Kumar',
      role: 'HR Manager, TechCorp',
      content: 'We found exceptional talent through this platform. The matching algorithm is incredibly accurate and saves us hours of screening.',
      avatar: '👨‍💼',
      rating: 5
    },
    {
      name: 'Dr. Anjali Singh',
      role: 'Ministry Official',
      content: 'This system has revolutionized how we manage internship placements. The fairness and transparency are outstanding.',
      avatar: '👩‍⚖️',
      rating: 5
    }
  ];

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="py-20 bg-gradient-to-br from-primary-50 via-secondary-50 to-accent-50 relative overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-r from-primary-100/20 to-secondary-100/20"></div>
        <div className="container relative z-10">
          <div className="text-center animate-fade-in">
            <div className="mb-6">
              <span className="inline-block px-4 py-2 bg-primary-100 text-primary-700 rounded-full text-sm font-semibold mb-4">
                🚀 Next-Generation Matchmaking
              </span>
            </div>
            <h1 className="mb-6">
              PM Internship Scheme
              <br />
              <span className="text-secondary-600">AI/ML Matchmaking System</span>
            </h1>
            <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
              Automated, fair, and scalable matchmaking for internships in the Prime Minister Internship Scheme. 
              Powered by cutting-edge AI technology to connect the right candidates with the right opportunities.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
              <button
                onClick={() => navigate('/login')}
                className="btn btn-primary btn-lg"
              >
                Get Started
                <span className="ml-2">→</span>
              </button>
              <button
                onClick={() => navigate('/register')}
                className="btn btn-outline btn-lg"
              >
                Create Account
              </button>
            </div>
          </div>
        </div>
        
        {/* Floating Elements */}
        <div className="absolute top-20 left-10 w-20 h-20 bg-primary-200 rounded-full opacity-60 animate-bounce"></div>
        <div className="absolute top-40 right-20 w-16 h-16 bg-secondary-200 rounded-full opacity-60 animate-bounce" style={{animationDelay: '0.5s'}}></div>
        <div className="absolute bottom-20 left-1/4 w-12 h-12 bg-accent-200 rounded-full opacity-60 animate-bounce" style={{animationDelay: '1s'}}></div>
      </section>

      {/* Stats Section */}
      <section className="py-16 bg-white">
        <div className="container">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
            {stats.map((stat, index) => (
              <div key={index} className="text-center animate-fade-in" style={{animationDelay: `${index * 0.1}s`}}>
                <div 
                  className="text-4xl font-bold mb-2"
                  style={{ color: stat.color }}
                >
                  {stat.number}
                </div>
                <div className="text-gray-600 font-medium">{stat.label}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-gray-50">
        <div className="container">
          <div className="text-center mb-16">
            <h2 className="mb-4">Why Choose Our Platform?</h2>
            <p className="text-xl text-gray-600 max-w-2xl mx-auto">
              Experience the future of internship matchmaking with our advanced AI-powered platform
            </p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {features.map((feature, index) => (
              <div 
                key={index} 
                className="card hover:scale-105 transition-all duration-300 animate-fade-in"
                style={{animationDelay: `${index * 0.1}s`}}
              >
                <div className="text-center mb-4">
                  <div 
                    className="w-16 h-16 mx-auto rounded-full flex items-center justify-center text-3xl mb-4"
                    style={{ background: feature.gradient }}
                  >
                    {feature.icon}
                  </div>
                  <h3 className="text-xl font-bold mb-3">{feature.title}</h3>
                  <p className="text-gray-600">{feature.description}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How It Works Section */}
      <section className="py-20 bg-white">
        <div className="container">
          <div className="text-center mb-16">
            <h2 className="mb-4">How It Works</h2>
            <p className="text-xl text-gray-600 max-w-2xl mx-auto">
              Simple, transparent, and efficient process to find your perfect internship match
            </p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center animate-slide-in">
              <div className="w-20 h-20 mx-auto bg-primary-100 rounded-full flex items-center justify-center text-3xl font-bold text-primary-600 mb-4">
                1
              </div>
              <h3 className="text-xl font-bold mb-3">Create Profile</h3>
              <p className="text-gray-600">
                Sign up and create a detailed profile with your skills, interests, and career goals
              </p>
            </div>
            
            <div className="text-center animate-slide-in" style={{animationDelay: '0.2s'}}>
              <div className="w-20 h-20 mx-auto bg-secondary-100 rounded-full flex items-center justify-center text-3xl font-bold text-secondary-600 mb-4">
                2
              </div>
              <h3 className="text-xl font-bold mb-3">AI Matching</h3>
              <p className="text-gray-600">
                Our advanced AI analyzes your profile and matches you with relevant internship opportunities
              </p>
            </div>
            
            <div className="text-center animate-slide-in" style={{animationDelay: '0.4s'}}>
              <div className="w-20 h-20 mx-auto bg-accent-100 rounded-full flex items-center justify-center text-3xl font-bold text-accent-600 mb-4">
                3
              </div>
              <h3 className="text-xl font-bold mb-3">Get Matched</h3>
              <p className="text-gray-600">
                Receive personalized recommendations and apply to internships that match your profile
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Testimonials Section */}
      <section className="py-20 bg-gradient-to-br from-primary-50 to-secondary-50">
        <div className="container">
          <div className="text-center mb-16">
            <h2 className="mb-4">What Our Users Say</h2>
            <p className="text-xl text-gray-600 max-w-2xl mx-auto">
              Hear from students, companies, and officials who have experienced the power of our platform
            </p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {testimonials.map((testimonial, index) => (
              <div 
                key={index} 
                className="card animate-fade-in"
                style={{animationDelay: `${index * 0.1}s`}}
              >
                <div className="flex items-center mb-4">
                  <div className="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center text-2xl mr-4">
                    {testimonial.avatar}
                  </div>
                  <div>
                    <h4 className="font-bold text-gray-800">{testimonial.name}</h4>
                    <p className="text-sm text-gray-600">{testimonial.role}</p>
                  </div>
                </div>
                <div className="flex mb-3">
                  {[...Array(testimonial.rating)].map((_, i) => (
                    <span key={i} className="text-yellow-400 text-lg">⭐</span>
                  ))}
                </div>
                <p className="text-gray-600 italic">"{testimonial.content}"</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-gradient-to-r from-primary-600 to-secondary-600 text-white">
        <div className="container text-center">
          <h2 className="text-4xl font-bold mb-6 text-white">
            Ready to Find Your Perfect Internship?
          </h2>
          <p className="text-xl mb-8 opacity-90 max-w-2xl mx-auto">
            Join thousands of students and companies who have already discovered the power of AI-driven matchmaking
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <button
              onClick={() => navigate('/register')}
              className="btn btn-secondary btn-lg"
            >
              Start Your Journey
              <span className="ml-2">🚀</span>
            </button>
            <button
              onClick={() => navigate('/login')}
              className="btn btn-outline btn-lg text-white border-white hover:bg-white hover:text-primary-600"
            >
              Sign In
            </button>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-12 bg-gray-900 text-white">
        <div className="container">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            <div>
              <h3 className="text-xl font-bold mb-4">PMIS Matchmaking</h3>
              <p className="text-gray-400 mb-4">
                Revolutionizing internship placements through AI-powered matchmaking
              </p>
            </div>
            <div>
              <h4 className="font-semibold mb-4">For Students</h4>
              <ul className="space-y-2 text-gray-400">
                <li><a href="#" className="hover:text-white transition-colors">Create Profile</a></li>
                <li><a href="#" className="hover:text-white transition-colors">Find Internships</a></li>
                <li><a href="#" className="hover:text-white transition-colors">Track Applications</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">For Companies</h4>
              <ul className="space-y-2 text-gray-400">
                <li><a href="#" className="hover:text-white transition-colors">Post Internships</a></li>
                <li><a href="#" className="hover:text-white transition-colors">Find Talent</a></li>
                <li><a href="#" className="hover:text-white transition-colors">Manage Applications</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Support</h4>
              <ul className="space-y-2 text-gray-400">
                <li><a href="#" className="hover:text-white transition-colors">Help Center</a></li>
                <li><a href="#" className="hover:text-white transition-colors">Contact Us</a></li>
                <li><a href="#" className="hover:text-white transition-colors">Privacy Policy</a></li>
              </ul>
            </div>
          </div>
          <div className="border-t border-gray-800 mt-8 pt-8 text-center text-gray-400">
            <p>&copy; 2024 PM Internship Scheme. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default HomePage;