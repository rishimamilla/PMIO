import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

const CompanyDashboard = () => {
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState('overview');

  const stats = [
    { label: 'Active Internships', value: '8', color: 'var(--primary-500)', icon: '💼' },
    { label: 'Total Applications', value: '156', color: 'var(--secondary-500)', icon: '📋' },
    { label: 'Interviews Conducted', value: '24', color: 'var(--accent-500)', icon: '🎯' },
    { label: 'Hired Interns', value: '12', color: 'var(--warning-500)', icon: '✅' }
  ];

  const recentApplications = [
    {
      id: 1,
      candidate: 'Priya Sharma',
      position: 'Software Development Intern',
      status: 'Under Review',
      appliedDate: '2024-01-15',
      matchScore: 92,
      skills: ['Python', 'React', 'Node.js'],
      statusColor: 'var(--warning-500)'
    },
    {
      id: 2,
      candidate: 'Rajesh Kumar',
      position: 'Data Science Intern',
      status: 'Shortlisted',
      appliedDate: '2024-01-14',
      matchScore: 88,
      skills: ['Machine Learning', 'Python', 'SQL'],
      statusColor: 'var(--accent-500)'
    },
    {
      id: 3,
      candidate: 'Anjali Singh',
      position: 'AI/ML Intern',
      status: 'Interview Scheduled',
      appliedDate: '2024-01-13',
      matchScore: 95,
      skills: ['TensorFlow', 'Python', 'Deep Learning'],
      statusColor: 'var(--primary-500)'
    }
  ];

  const activeInternships = [
    {
      id: 1,
      title: 'Software Development Intern',
      department: 'Engineering',
      location: 'Bangalore',
      duration: '6 months',
      stipend: '₹15,000/month',
      applications: 45,
      status: 'Active',
      postedDate: '2024-01-01'
    },
    {
      id: 2,
      title: 'Data Science Intern',
      department: 'Analytics',
      location: 'Mumbai',
      duration: '4 months',
      stipend: '₹12,000/month',
      applications: 32,
      status: 'Active',
      postedDate: '2024-01-05'
    },
    {
      id: 3,
      title: 'Marketing Intern',
      department: 'Marketing',
      location: 'Delhi',
      duration: '3 months',
      stipend: '₹10,000/month',
      applications: 28,
      status: 'Active',
      postedDate: '2024-01-10'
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
              <div className="w-10 h-10 bg-gradient-to-r from-secondary-500 to-accent-500 rounded-lg flex items-center justify-center text-white font-bold mr-4">
                TC
              </div>
              <div>
                <h1 className="text-xl font-bold text-gray-800">Company Dashboard</h1>
                <p className="text-sm text-gray-600">TechCorp India - HR Department</p>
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
                { id: 'internships', label: 'Internships', icon: '💼' },
                { id: 'analytics', label: 'Analytics', icon: '📈' }
              ].map((tab) => (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`py-4 px-1 border-b-2 font-medium text-sm flex items-center ${
                    activeTab === tab.id
                      ? 'border-secondary-500 text-secondary-600'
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
                <p className="card-subtitle">Latest candidate applications</p>
              </div>
              <div className="space-y-4">
                {recentApplications.map((app) => (
                  <div key={app.id} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                    <div className="flex-1">
                      <h4 className="font-semibold text-gray-800">{app.candidate}</h4>
                      <p className="text-sm text-gray-600">{app.position}</p>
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
                      <div className="flex flex-wrap gap-1 mt-2">
                        {app.skills.map((skill, index) => (
                          <span 
                            key={index}
                            className="px-2 py-1 bg-secondary-100 text-secondary-700 text-xs rounded-full"
                          >
                            {skill}
                          </span>
                        ))}
                      </div>
                    </div>
                    <div className="text-right">
                      <p className="text-xs text-gray-500">{app.appliedDate}</p>
                      <button className="btn btn-primary btn-sm mt-2">
                        Review
                      </button>
                    </div>
                  </div>
                ))}
              </div>
              <div className="card-footer">
                <button className="btn btn-secondary btn-sm">
                  View All Applications
                </button>
              </div>
            </div>

            {/* Quick Actions */}
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Quick Actions</h3>
                <p className="card-subtitle">Manage your internships and candidates</p>
              </div>
              <div className="space-y-3">
                <button className="w-full btn btn-secondary text-left">
                  ➕ Post New Internship
                </button>
                <button className="w-full btn btn-primary text-left">
                  👥 Review Applications
                </button>
                <button className="w-full btn btn-accent text-left">
                  📊 View Analytics
                </button>
                <button className="w-full btn btn-outline text-left">
                  ⚙️ Company Settings
                </button>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'applications' && (
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">All Applications</h3>
              <p className="card-subtitle">Review and manage candidate applications</p>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-gray-200">
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Candidate</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Position</th>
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
                        <div className="font-medium text-gray-800">{app.candidate}</div>
                        <div className="text-sm text-gray-500">{app.skills.join(', ')}</div>
                      </td>
                      <td className="py-3 px-4 text-gray-600">{app.position}</td>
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
                              className="bg-secondary-500 h-2 rounded-full"
                              style={{ width: `${app.matchScore}%` }}
                            ></div>
                          </div>
                          <span className="text-sm font-medium">{app.matchScore}%</span>
                        </div>
                      </td>
                      <td className="py-3 px-4 text-gray-600">{app.appliedDate}</td>
                      <td className="py-3 px-4">
                        <div className="flex space-x-2">
                          <button className="text-secondary-600 hover:text-secondary-700 text-sm font-medium">
                            Review
                          </button>
                          <button className="text-primary-600 hover:text-primary-700 text-sm font-medium">
                            Schedule
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {activeTab === 'internships' && (
          <div className="space-y-6">
            <div className="flex justify-between items-center">
              <h3 className="text-xl font-bold text-gray-800">Active Internships</h3>
              <button className="btn btn-secondary">
                ➕ Post New Internship
              </button>
            </div>
            
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {activeInternships.map((internship) => (
                <div key={internship.id} className="card hover:scale-105 transition-transform">
                  <div className="card-header">
                    <div className="flex items-center justify-between mb-2">
                      <h3 className="card-title text-lg">{internship.title}</h3>
                      <span className="text-sm font-bold text-secondary-600">{internship.applications} Applications</span>
                    </div>
                    <p className="card-subtitle">{internship.department}</p>
                  </div>
                  <div className="card-body">
                    <div className="space-y-3">
                      <div className="flex items-center text-sm text-gray-600">
                        <span className="mr-2">📍</span>
                        {internship.location}
                      </div>
                      <div className="flex items-center text-sm text-gray-600">
                        <span className="mr-2">⏱️</span>
                        {internship.duration}
                      </div>
                      <div className="flex items-center text-sm text-gray-600">
                        <span className="mr-2">💰</span>
                        {internship.stipend}
                      </div>
                      <div className="flex items-center text-sm text-gray-600">
                        <span className="mr-2">📅</span>
                        Posted: {internship.postedDate}
                      </div>
                    </div>
                  </div>
                  <div className="card-footer">
                    <div className="flex space-x-2">
                      <button className="btn btn-primary btn-sm flex-1">
                        View Applications
                      </button>
                      <button className="btn btn-outline btn-sm">
                        Edit
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {activeTab === 'analytics' && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Application Trends</h3>
                <p className="card-subtitle">Monthly application statistics</p>
              </div>
              <div className="h-64 flex items-center justify-center bg-gray-50 rounded-lg">
                <div className="text-center">
                  <div className="text-4xl mb-2">📊</div>
                  <p className="text-gray-600">Chart visualization would go here</p>
                </div>
              </div>
            </div>

            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Top Skills</h3>
                <p className="card-subtitle">Most requested skills in applications</p>
              </div>
              <div className="space-y-3">
                {[
                  { skill: 'Python', count: 45, percentage: 85 },
                  { skill: 'JavaScript', count: 38, percentage: 72 },
                  { skill: 'React', count: 32, percentage: 60 },
                  { skill: 'Machine Learning', count: 28, percentage: 53 },
                  { skill: 'Data Analysis', count: 25, percentage: 47 }
                ].map((item, index) => (
                  <div key={index} className="flex items-center justify-between">
                    <span className="font-medium text-gray-700">{item.skill}</span>
                    <div className="flex items-center">
                      <div className="w-24 bg-gray-200 rounded-full h-2 mr-2">
                        <div 
                          className="bg-accent-500 h-2 rounded-full"
                          style={{ width: `${item.percentage}%` }}
                        ></div>
                      </div>
                      <span className="text-sm text-gray-600">{item.count}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default CompanyDashboard;