import axios from 'axios';
import toast from 'react-hot-toast';

// Create axios instance
const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || 'http://localhost:5000/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('accessToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle token refresh
api.interceptors.response.use(
  (response) => {
    return response;
  },
  async (error) => {
    const originalRequest = error.config;

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      try {
        const refreshToken = localStorage.getItem('refreshToken');
        if (refreshToken) {
          const response = await axios.post(
            `${process.env.REACT_APP_API_URL || 'http://localhost:5000/api'}/auth/refresh`,
            {},
            {
              headers: {
                Authorization: `Bearer ${refreshToken}`,
              },
            }
          );

          const { access_token } = response.data;
          localStorage.setItem('accessToken', access_token);
          
          // Retry original request with new token
          originalRequest.headers.Authorization = `Bearer ${access_token}`;
          return api(originalRequest);
        }
      } catch (refreshError) {
        // Refresh failed, redirect to login
        localStorage.removeItem('accessToken');
        localStorage.removeItem('refreshToken');
        window.location.href = '/login';
        return Promise.reject(refreshError);
      }
    }

    // Handle other errors
    if (error.response?.status >= 500) {
      toast.error('Server error. Please try again later.');
    } else if (error.response?.status === 404) {
      toast.error('Resource not found.');
    } else if (error.response?.status === 403) {
      toast.error('Access denied.');
    }

    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  login: (email, password) => api.post('/auth/login', { email, password }),
  register: (email, password, role) => api.post('/auth/register', { email, password, role }),
  logout: () => api.post('/auth/logout'),
  refreshToken: () => api.post('/auth/refresh'),
  getCurrentUser: () => api.get('/auth/me'),
  changePassword: (currentPassword, newPassword) => 
    api.post('/auth/change-password', { current_password: currentPassword, new_password: newPassword }),
  forgotPassword: (email) => api.post('/auth/forgot-password', { email }),
  verifyEmail: () => api.post('/auth/verify-email'),
};

// Candidate API
export const candidateAPI = {
  getProfile: () => api.get('/candidates/profile'),
  createProfile: (data) => api.post('/candidates/profile', data),
  updateProfile: (data) => api.put('/candidates/profile', data),
  addEducation: (data) => api.post('/candidates/education', data),
  updateEducation: (id, data) => api.put(`/candidates/education/${id}`, data),
  deleteEducation: (id) => api.delete(`/candidates/education/${id}`),
  addSkill: (data) => api.post('/candidates/skills', data),
  updateSkill: (id, data) => api.put(`/candidates/skills/${id}`, data),
  deleteSkill: (id) => api.delete(`/candidates/skills/${id}`),
  addExperience: (data) => api.post('/candidates/experience', data),
  updateExperience: (id, data) => api.put(`/candidates/experience/${id}`, data),
  deleteExperience: (id) => api.delete(`/candidates/experience/${id}`),
  getApplications: () => api.get('/candidates/applications'),
  getRecommendations: () => api.get('/candidates/recommendations'),
};

// Company API
export const companyAPI = {
  getProfile: () => api.get('/companies/profile'),
  createProfile: (data) => api.post('/companies/profile', data),
  updateProfile: (data) => api.put('/companies/profile', data),
  getInternships: () => api.get('/companies/internships'),
  createInternship: (data) => api.post('/companies/internships', data),
  updateInternship: (id, data) => api.put(`/companies/internships/${id}`, data),
  deleteInternship: (id) => api.delete(`/companies/internships/${id}`),
  getApplications: (internshipId) => api.get(`/companies/internships/${internshipId}/applications`),
  reviewApplication: (applicationId, data) => api.post(`/companies/applications/${applicationId}/review`, data),
};

// Internship API
export const internshipAPI = {
  getAll: (params) => api.get('/internships', { params }),
  getById: (id) => api.get(`/internships/${id}`),
  search: (query) => api.get('/internships/search', { params: { q: query } }),
  getFeatured: () => api.get('/internships/featured'),
  getByCategory: (category) => api.get(`/internships/category/${category}`),
  getByLocation: (location) => api.get(`/internships/location/${location}`),
};

// Application API
export const applicationAPI = {
  create: (data) => api.post('/applications', data),
  getById: (id) => api.get(`/applications/${id}`),
  update: (id, data) => api.put(`/applications/${id}`, data),
  delete: (id) => api.delete(`/applications/${id}`),
  submit: (id) => api.post(`/applications/${id}/submit`),
  withdraw: (id) => api.post(`/applications/${id}/withdraw`),
  getStatus: (id) => api.get(`/applications/${id}/status`),
};

// Matching API
export const matchingAPI = {
  getMatches: (candidateId) => api.get(`/matching/candidate/${candidateId}`),
  getMatchesForInternship: (internshipId) => api.get(`/matching/internship/${internshipId}`),
  runMatching: (data) => api.post('/matching/run', data),
  getMatchingResults: (params) => api.get('/matching/results', { params }),
  getMatchingStats: () => api.get('/matching/stats'),
};

// Admin API
export const adminAPI = {
  getUsers: (params) => api.get('/admin/users', { params }),
  getUserById: (id) => api.get(`/admin/users/${id}`),
  updateUser: (id, data) => api.put(`/admin/users/${id}`, data),
  deleteUser: (id) => api.delete(`/admin/users/${id}`),
  getPolicies: () => api.get('/admin/policies'),
  createPolicy: (data) => api.post('/admin/policies', data),
  updatePolicy: (id, data) => api.put(`/admin/policies/${id}`, data),
  deletePolicy: (id) => api.delete(`/admin/policies/${id}`),
  getAnalytics: (params) => api.get('/admin/analytics', { params }),
  getDashboardStats: () => api.get('/admin/dashboard/stats'),
  getQuotaStatus: () => api.get('/admin/quota-status'),
  runBatchMatching: () => api.post('/admin/matching/batch'),
};

// Analytics API
export const analyticsAPI = {
  getDashboardStats: () => api.get('/analytics/dashboard'),
  getMatchingStats: () => api.get('/analytics/matching'),
  getUserStats: () => api.get('/analytics/users'),
  getApplicationStats: () => api.get('/analytics/applications'),
  getPolicyStats: () => api.get('/analytics/policies'),
  getReports: (params) => api.get('/analytics/reports', { params }),
  exportData: (format, params) => api.get(`/analytics/export/${format}`, { params }),
};

export default api;
