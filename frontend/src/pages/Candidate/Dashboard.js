import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

const CandidateDashboard = () => {
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState('overview');

  const stats = [
    { label: 'Profile Completion', value: '85%', color: 'var(--primary-500)', icon: '📊' },
    { label: 'Applications Sent', value: '12', color: 'var(--secondary-500)', icon: '📝' },
    { label: 'Interviews Scheduled', value: '3', color: 'var(--accent-500)', icon: '🎯' },
    { label: 'Offers Received', value: '1', color: 'var(--warning-500)', icon: '🎉' }
  ];

  const recentApplications = [
    {
      id: 1,
      company: 'TechCorp India',
      position: 'Software Development Intern',
      status: 'Under Review',
      appliedDate: '2024-01-15',
      matchScore: 92,
      statusColor: 'var(--warning-500)'
    },
    {
      id: 2,
      company: 'DataFlow Solutions',
      position: 'Data Science Intern',
      status: 'Shortlisted',
      appliedDate: '2024-01-12',
      matchScore: 88,
      statusColor: 'var(--accent-500)'
    },
    {
      id: 3,
      company: 'InnovateLab',
      position: 'AI/ML Intern',
      status: 'Interview Scheduled',
      appliedDate: '2024-01-10',
      matchScore: 95,
      statusColor: 'var(--primary-500)'
    }
  ];

  const recommendations = [
    {
      id: 1,
      company: 'CloudTech Systems',
      position: 'Cloud Computing Intern',
      matchScore: 94,
      skills: ['AWS', 'Python', 'Docker'],
      location: 'Bangalore',
      duration: '6 months',
      stipend: '₹15,000/month'
    },
    {
      id: 2,
      company: 'CyberSec Pro',
      position: 'Cybersecurity Intern',
      matchScore: 89,
      skills: ['Security', 'Networking', 'Linux'],
      location: 'Mumbai',
      duration: '4 months',
      stipend: '₹12,000/month'
    },
    {
      id: 3,
      company: 'BlockChain India',
      position: 'Blockchain Developer Intern',
      matchScore: 91,
      skills: ['Solidity', 'Web3', 'JavaScript'],
      location: 'Delhi',
      duration: '8 months',
      stipend: '₹18,000/month'
    }
  ];

  const handleLogout = () => {
    navigate('/');
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="container py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center">
              <div className="w-10 h-10 bg-gradient-to-r from-primary-500 to-secondary-500 rounded-lg flex items-center justify-center text-white font-bold mr-4">
                PMIS
              </div>
              <div>
                <h1 className="text-xl font-bold text-gray-800">Candidate Dashboard</h1>
                <p className="text-sm text-gray-600">Welcome back, Priya Sharma!</p>
              </div>
            </div>
            <div className="flex items-center space-x-4">
              <button className="btn btn-outline btn-sm">
                🔔 Notifications
              </button>
              <button 
                onClick={handleLogout}
                className="btn btn-ghost btn-sm"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      <div className="container py-8">
        {/* Stats Overview */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          {stats.map((stat, index) => (
            <div key={index} className="card animate-fade-in" style={{animationDelay: `${index * 0.1}s`}}>
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm text-gray-600 mb-1">{stat.label}</p>
                  <p 
                    className="text-2xl font-bold"
                    style={{ color: stat.color }}
                  >
                    {stat.value}
                  </p>
                </div>
                <div className="text-3xl">{stat.icon}</div>
              </div>
            </div>
          ))}
        </div>

        {/* Navigation Tabs */}
        <div className="bg-white rounded-lg shadow-sm mb-8">
          <div className="border-b border-gray-200">
            <nav className="flex space-x-8 px-6">
              {[
                { id: 'overview', label: 'Overview', icon: '📊' },
                { id: 'applications', label: 'Applications', icon: '📝' },
                { id: 'recommendations', label: 'Recommendations', icon: '🎯' },
                { id: 'profile', label: 'Profile', icon: '👤' }
              ].map((tab) => (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`py-4 px-1 border-b-2 font-medium text-sm flex items-center ${
                    activeTab === tab.id
                      ? 'border-primary-500 text-primary-600'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                  }`}
                >
                  <span className="mr-2">{tab.icon}</span>
                  {tab.label}
                </button>
              ))}
            </nav>
          </div>
        </div>

        {/* Tab Content */}
        {activeTab === 'overview' && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {/* Recent Applications */}
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Recent Applications</h3>
                <p className="card-subtitle">Your latest internship applications</p>
              </div>
              <div className="space-y-4">
                {recentApplications.map((app) => (
                  <div key={app.id} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                    <div className="flex-1">
                      <h4 className="font-semibold text-gray-800">{app.position}</h4>
                      <p className="text-sm text-gray-600">{app.company}</p>
                      <div className="flex items-center mt-2">
                        <span 
                          className="inline-block w-2 h-2 rounded-full mr-2"
                          style={{ backgroundColor: app.statusColor }}
                        ></span>
                        <span className="text-sm font-medium" style={{ color: app.statusColor }}>
                          {app.status}
                        </span>
                        <span className="text-sm text-gray-500 ml-4">
                          Match: {app.matchScore}%
                        </span>
                      </div>
                    </div>
                    <div className="text-right">
                      <p className="text-xs text-gray-500">{app.appliedDate}</p>
                    </div>
                  </div>
                ))}
              </div>
              <div className="card-footer">
                <button className="btn btn-primary btn-sm">
                  View All Applications
                </button>
              </div>
            </div>

            {/* Quick Actions */}
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Quick Actions</h3>
                <p className="card-subtitle">Manage your profile and applications</p>
              </div>
              <div className="space-y-3">
                <button className="w-full btn btn-primary text-left">
                  ✏️ Update Profile
                </button>
                <button className="w-full btn btn-secondary text-left">
                  🔍 Browse Internships
                </button>
                <button className="w-full btn btn-accent text-left">
                  📊 View Analytics
                </button>
                <button className="w-full btn btn-outline text-left">
                  ⚙️ Settings
                </button>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'applications' && (
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">All Applications</h3>
              <p className="card-subtitle">Track your internship applications</p>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-gray-200">
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Position</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Company</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Status</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Match Score</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Applied Date</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {recentApplications.map((app) => (
                    <tr key={app.id} className="border-b border-gray-100 hover:bg-gray-50">
                      <td className="py-3 px-4">
                        <div className="font-medium text-gray-800">{app.position}</div>
                      </td>
                      <td className="py-3 px-4 text-gray-600">{app.company}</td>
                      <td className="py-3 px-4">
                        <span 
                          className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium"
                          style={{ 
                            backgroundColor: `${app.statusColor}20`,
                            color: app.statusColor
                          }}
                        >
                          {app.status}
                        </span>
                      </td>
                      <td className="py-3 px-4">
                        <div className="flex items-center">
                          <div className="w-16 bg-gray-200 rounded-full h-2 mr-2">
                            <div 
                              className="bg-primary-500 h-2 rounded-full"
                              style={{ width: `${app.matchScore}%` }}
                            ></div>
                          </div>
                          <span className="text-sm font-medium">{app.matchScore}%</span>
                        </div>
                      </td>
                      <td className="py-3 px-4 text-gray-600">{app.appliedDate}</td>
                      <td className="py-3 px-4">
                        <button className="text-primary-600 hover:text-primary-700 text-sm font-medium">
                          View Details
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {activeTab === 'recommendations' && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {recommendations.map((rec) => (
              <div key={rec.id} className="card hover:scale-105 transition-transform">
                <div className="card-header">
                  <div className="flex items-center justify-between mb-2">
                    <h3 className="card-title text-lg">{rec.position}</h3>
                    <span className="text-sm font-bold text-primary-600">{rec.matchScore}% Match</span>
                  </div>
                  <p className="card-subtitle">{rec.company}</p>
                </div>
                <div className="card-body">
                  <div className="space-y-3">
                    <div className="flex items-center text-sm text-gray-600">
                      <span className="mr-2">📍</span>
                      {rec.location}
                    </div>
                    <div className="flex items-center text-sm text-gray-600">
                      <span className="mr-2">⏱️</span>
                      {rec.duration}
                    </div>
                    <div className="flex items-center text-sm text-gray-600">
                      <span className="mr-2">💰</span>
                      {rec.stipend}
                    </div>
                    <div className="flex flex-wrap gap-1 mt-3">
                      {rec.skills.map((skill, index) => (
                        <span 
                          key={index}
                          className="px-2 py-1 bg-primary-100 text-primary-700 text-xs rounded-full"
                        >
                          {skill}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
                <div className="card-footer">
                  <button className="btn btn-primary btn-sm w-full">
                    Apply Now
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}

        {activeTab === 'profile' && (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <div className="lg:col-span-2">
              <div className="card">
                <div className="card-header">
                  <h3 className="card-title">Profile Information</h3>
                  <p className="card-subtitle">Manage your personal and professional details</p>
                </div>
                <div className="space-y-6">
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div className="form-group">
                      <label className="form-label">First Name</label>
                      <input type="text" className="form-input" defaultValue="Priya" />
                    </div>
                    <div className="form-group">
                      <label className="form-label">Last Name</label>
                      <input type="text" className="form-input" defaultValue="Sharma" />
                    </div>
                  </div>
                  <div className="form-group">
                    <label className="form-label">Email</label>
                    <input type="email" className="form-input" defaultValue="priya.sharma@university.edu" />
                  </div>
                  <div className="form-group">
                    <label className="form-label">Phone</label>
                    <input type="tel" className="form-input" defaultValue="+91 98765 43210" />
                  </div>
                  <div className="form-group">
                    <label className="form-label">Skills</label>
                    <textarea 
                      className="form-input form-textarea" 
                      defaultValue="Python, JavaScript, React, Node.js, Machine Learning, Data Analysis"
                    ></textarea>
                  </div>
                  <div className="form-group">
                    <label className="form-label">Education</label>
                    <textarea 
                      className="form-input form-textarea" 
                      defaultValue="B.Tech Computer Science - Indian Institute of Technology, Delhi (2021-2025)"
                    ></textarea>
                  </div>
                </div>
                <div className="card-footer">
                  <button className="btn btn-primary">Save Changes</button>
                </div>
              </div>
            </div>
            
            <div>
              <div className="card">
                <div className="card-header">
                  <h3 className="card-title">Profile Completion</h3>
                </div>
                <div className="text-center">
                  <div className="w-24 h-24 mx-auto mb-4 relative">
                    <svg className="w-24 h-24 transform -rotate-90" viewBox="0 0 100 100">
                      <circle
                        cx="50"
                        cy="50"
                        r="40"
                        stroke="var(--gray-200)"
                        strokeWidth="8"
                        fill="none"
                      />
                      <circle
                        cx="50"
                        cy="50"
                        r="40"
                        stroke="var(--primary-500)"
                        strokeWidth="8"
                        fill="none"
                        strokeDasharray="251.2"
                        strokeDashoffset="37.68"
                      />
                    </svg>
                    <div className="absolute inset-0 flex items-center justify-center">
                      <span className="text-2xl font-bold text-primary-600">85%</span>
                    </div>
                  </div>
                  <p className="text-gray-600 mb-4">Complete your profile to get better matches</p>
                  <button className="btn btn-primary btn-sm">Complete Profile</button>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default CandidateDashboard;