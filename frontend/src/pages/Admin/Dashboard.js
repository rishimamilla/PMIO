import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

const AdminDashboard = () => {
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState('overview');

  const stats = [
    { label: 'Total Users', value: '2,847', color: 'var(--primary-500)', icon: '👥', change: '+12%' },
    { label: 'Active Internships', value: '156', color: 'var(--secondary-500)', icon: '💼', change: '+8%' },
    { label: 'Total Applications', value: '4,523', color: 'var(--accent-500)', icon: '📋', change: '+23%' },
    { label: 'Successful Matches', value: '1,234', color: 'var(--warning-500)', icon: '✅', change: '+15%' }
  ];

  const recentActivities = [
    {
      id: 1,
      type: 'user_registration',
      user: 'Priya Sharma',
      action: 'registered as candidate',
      timestamp: '2 minutes ago',
      icon: '👤',
      color: 'var(--primary-500)'
    },
    {
      id: 2,
      type: 'application_submitted',
      user: 'Rajesh Kumar',
      action: 'applied for Software Development Intern',
      timestamp: '15 minutes ago',
      icon: '📝',
      color: 'var(--secondary-500)'
    },
    {
      id: 3,
      type: 'match_completed',
      user: 'System',
      action: 'completed 25 new matches',
      timestamp: '1 hour ago',
      icon: '🎯',
      color: 'var(--accent-500)'
    },
    {
      id: 4,
      type: 'company_joined',
      user: 'TechCorp India',
      action: 'joined the platform',
      timestamp: '2 hours ago',
      icon: '🏢',
      color: 'var(--warning-500)'
    }
  ];

  const systemHealth = [
    { metric: 'API Response Time', value: '45ms', status: 'good', color: 'var(--accent-500)' },
    { metric: 'Database Performance', value: '98.5%', status: 'excellent', color: 'var(--accent-500)' },
    { metric: 'Server Uptime', value: '99.9%', status: 'excellent', color: 'var(--accent-500)' },
    { metric: 'Active Connections', value: '1,234', status: 'normal', color: 'var(--primary-500)' }
  ];

  const userStats = [
    { role: 'Candidates', count: 1847, percentage: 65, color: 'var(--primary-500)' },
    { role: 'Companies', count: 523, percentage: 18, color: 'var(--secondary-500)' },
    { role: 'Admins', count: 12, percentage: 1, color: 'var(--accent-500)' },
    { role: 'Ministry Officials', count: 465, percentage: 16, color: 'var(--warning-500)' }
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
              <div className="w-10 h-10 bg-gradient-to-r from-accent-500 to-warning-500 rounded-lg flex items-center justify-center text-white font-bold mr-4">
                A
              </div>
              <div>
                <h1 className="text-xl font-bold text-gray-800">Admin Dashboard</h1>
                <p className="text-sm text-gray-600">System Administration & Analytics</p>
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
                  <p className="text-xs text-green-600 font-medium">{stat.change} from last month</p>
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
                { id: 'users', label: 'Users', icon: '👥' },
                { id: 'system', label: 'System', icon: '⚙️' },
                { id: 'analytics', label: 'Analytics', icon: '📈' }
              ].map((tab) => (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`py-4 px-1 border-b-2 font-medium text-sm flex items-center ${
                    activeTab === tab.id
                      ? 'border-accent-500 text-accent-600'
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
            {/* Recent Activities */}
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Recent Activities</h3>
                <p className="card-subtitle">Latest system activities and user actions</p>
              </div>
              <div className="space-y-4">
                {recentActivities.map((activity) => (
                  <div key={activity.id} className="flex items-center p-3 bg-gray-50 rounded-lg">
                    <div 
                      className="w-10 h-10 rounded-full flex items-center justify-center text-lg mr-3"
                      style={{ backgroundColor: `${activity.color}20` }}
                    >
                      {activity.icon}
                    </div>
                    <div className="flex-1">
                      <p className="font-medium text-gray-800">
                        <span className="font-semibold">{activity.user}</span> {activity.action}
                      </p>
                      <p className="text-sm text-gray-500">{activity.timestamp}</p>
                    </div>
                  </div>
                ))}
              </div>
              <div className="card-footer">
                <button className="btn btn-accent btn-sm">
                  View All Activities
                </button>
              </div>
            </div>

            {/* System Health */}
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">System Health</h3>
                <p className="card-subtitle">Real-time system performance metrics</p>
              </div>
              <div className="space-y-4">
                {systemHealth.map((metric, index) => (
                  <div key={index} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                    <div>
                      <p className="font-medium text-gray-800">{metric.metric}</p>
                      <p className="text-sm text-gray-600 capitalize">{metric.status}</p>
                    </div>
                    <div className="text-right">
                      <p 
                        className="text-lg font-bold"
                        style={{ color: metric.color }}
                      >
                        {metric.value}
                      </p>
                    </div>
                  </div>
                ))}
              </div>
              <div className="card-footer">
                <button className="btn btn-primary btn-sm">
                  View Detailed Metrics
                </button>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'users' && (
          <div className="space-y-8">
            {/* User Statistics */}
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">User Distribution</h3>
                <p className="card-subtitle">Breakdown of users by role</p>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                {userStats.map((stat, index) => (
                  <div key={index} className="text-center">
                    <div className="w-20 h-20 mx-auto mb-4 relative">
                      <svg className="w-20 h-20 transform -rotate-90" viewBox="0 0 100 100">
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
                          stroke={stat.color}
                          strokeWidth="8"
                          fill="none"
                          strokeDasharray="251.2"
                          strokeDashoffset={251.2 - (stat.percentage * 2.512)}
                        />
                      </svg>
                      <div className="absolute inset-0 flex items-center justify-center">
                        <span className="text-sm font-bold" style={{ color: stat.color }}>
                          {stat.percentage}%
                        </span>
                      </div>
                    </div>
                    <h4 className="font-semibold text-gray-800">{stat.role}</h4>
                    <p className="text-2xl font-bold" style={{ color: stat.color }}>
                      {stat.count.toLocaleString()}
                    </p>
                  </div>
                ))}
              </div>
            </div>

            {/* User Management Actions */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              <div className="card">
                <div className="card-header">
                  <h3 className="card-title">User Management</h3>
                </div>
                <div className="space-y-3">
                  <button className="w-full btn btn-primary text-left">
                    👥 View All Users
                  </button>
                  <button className="w-full btn btn-secondary text-left">
                    ➕ Add New User
                  </button>
                  <button className="w-full btn btn-accent text-left">
                    🔍 Search Users
                  </button>
                  <button className="w-full btn btn-outline text-left">
                    📊 User Analytics
                  </button>
                </div>
              </div>

              <div className="card">
                <div className="card-header">
                  <h3 className="card-title">Role Management</h3>
                </div>
                <div className="space-y-3">
                  <button className="w-full btn btn-primary text-left">
                    🎭 Manage Roles
                  </button>
                  <button className="w-full btn btn-secondary text-left">
                    🔐 Permissions
                  </button>
                  <button className="w-full btn btn-accent text-left">
                    📋 Role Analytics
                  </button>
                </div>
              </div>

              <div className="card">
                <div className="card-header">
                  <h3 className="card-title">Security</h3>
                </div>
                <div className="space-y-3">
                  <button className="w-full btn btn-primary text-left">
                    🔒 Security Settings
                  </button>
                  <button className="w-full btn btn-secondary text-left">
                    📝 Audit Logs
                  </button>
                  <button className="w-full btn btn-accent text-left">
                    🚨 Alerts
                  </button>
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'system' && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">System Configuration</h3>
                <p className="card-subtitle">Manage system settings and configurations</p>
              </div>
              <div className="space-y-4">
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div>
                    <p className="font-medium text-gray-800">AI Matching Engine</p>
                    <p className="text-sm text-gray-600">Status: Active</p>
                  </div>
                  <button className="btn btn-primary btn-sm">Configure</button>
                </div>
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div>
                    <p className="font-medium text-gray-800">Email Notifications</p>
                    <p className="text-sm text-gray-600">Status: Enabled</p>
                  </div>
                  <button className="btn btn-secondary btn-sm">Configure</button>
                </div>
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div>
                    <p className="font-medium text-gray-800">Data Backup</p>
                    <p className="text-sm text-gray-600">Last backup: 2 hours ago</p>
                  </div>
                  <button className="btn btn-accent btn-sm">Backup Now</button>
                </div>
              </div>
            </div>

            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Database Management</h3>
                <p className="card-subtitle">Database operations and maintenance</p>
              </div>
              <div className="space-y-4">
                <div className="p-4 bg-gray-50 rounded-lg">
                  <h4 className="font-semibold text-gray-800 mb-2">Database Size</h4>
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-sm text-gray-600">Used: 2.4 GB</span>
                    <span className="text-sm text-gray-600">Total: 10 GB</span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-2">
                    <div className="bg-accent-500 h-2 rounded-full" style={{ width: '24%' }}></div>
                  </div>
                </div>
                <div className="flex space-x-2">
                  <button className="btn btn-primary btn-sm">Optimize</button>
                  <button className="btn btn-secondary btn-sm">Cleanup</button>
                  <button className="btn btn-accent btn-sm">Export</button>
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'analytics' && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Platform Analytics</h3>
                <p className="card-subtitle">Overall platform performance metrics</p>
              </div>
              <div className="h-64 flex items-center justify-center bg-gray-50 rounded-lg">
                <div className="text-center">
                  <div className="text-4xl mb-2">📊</div>
                  <p className="text-gray-600">Analytics charts would be displayed here</p>
                </div>
              </div>
            </div>

            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Matching Performance</h3>
                <p className="card-subtitle">AI matching algorithm effectiveness</p>
              </div>
              <div className="space-y-4">
                <div className="flex items-center justify-between">
                  <span className="text-gray-700">Match Accuracy</span>
                  <span className="text-2xl font-bold text-accent-600">94.2%</span>
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-gray-700">Average Processing Time</span>
                  <span className="text-2xl font-bold text-primary-600">1.2s</span>
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-gray-700">Daily Matches</span>
                  <span className="text-2xl font-bold text-secondary-600">156</span>
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-gray-700">Success Rate</span>
                  <span className="text-2xl font-bold text-warning-600">87.5%</span>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default AdminDashboard;