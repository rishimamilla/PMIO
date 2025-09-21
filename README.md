# 🚀 PM Internship Scheme (PMIS) AI/ML Matchmaking System

A comprehensive, modern web application for automated internship matching using AI/ML algorithms, built for the Prime Minister Internship Scheme.

## ✨ Features

- **🤖 AI-Powered Matching**: Advanced machine learning algorithms for optimal candidate-internship matching
- **🎨 Modern UI/UX**: Vibrant, responsive design with smooth animations and gradients
- **👥 Multi-Role Support**: Dedicated dashboards for candidates, companies, and administrators
- **🔒 Secure Authentication**: JWT-based authentication with role-based access control
- **📊 Real-time Analytics**: Comprehensive dashboards and performance metrics
- **📱 Mobile-First Design**: Fully responsive across all devices
- **🌐 Multilingual Ready**: Support for multiple Indian languages

## 🛠️ Tech Stack

### Frontend
- **React 18** with modern hooks
- **React Router** for navigation
- **Redux Toolkit** for state management
- **React Query** for data fetching
- **Custom CSS** with modern design system
- **React Hot Toast** for notifications

### Backend
- **Flask** with SQLAlchemy ORM
- **PostgreSQL** database
- **Redis** for caching
- **JWT** authentication
- **Flask-CORS** for cross-origin requests
- **Flask-Limiter** for rate limiting

### Infrastructure
- **Docker** for containerization
- **Nginx** for reverse proxy
- **Celery** for background tasks (optional)

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- Docker Desktop
- Git

### 1. Clone Repository
```bash
git clone <repository-url>
cd SIH-25
```

### 2. Start Database
```bash
# Using Docker
docker run -d --name pmis-postgres -e POSTGRES_DB=pmis_matchmaking -e POSTGRES_USER=pmis_user -e POSTGRES_PASSWORD=pmis_password -p 5432:5432 postgres:13
docker run -d --name pmis-redis -p 6379:6379 redis:6-alpine
```

### 3. Setup Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### 4. Setup Frontend (New Terminal)
```bash
cd frontend
npm install
npm start
```

### 5. Access Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:5000
- **Health Check**: http://localhost:5000/health

## 👤 Demo Credentials

- **Admin**: admin@pmis.gov.in / password123
- **Company**: company@techcorp.com / password123
- **Candidate**: student@university.edu / password123

## 📁 Project Structure

```
SIH-25/
├── backend/                 # Flask backend
│   ├── app/
│   │   ├── auth/           # Authentication routes
│   │   ├── candidates/     # Candidate management
│   │   ├── companies/      # Company management
│   │   ├── internships/    # Internship management
│   │   ├── applications/   # Application management
│   │   ├── matching/       # AI matching algorithms
│   │   ├── admin/          # Admin panel
│   │   └── models/         # Database models
│   ├── tests/              # Unit tests
│   └── requirements.txt    # Python dependencies
├── frontend/               # React frontend
│   ├── src/
│   │   ├── pages/          # Page components
│   │   ├── store/          # Redux store
│   │   └── services/       # API services
│   └── package.json        # Node dependencies
├── database/               # Database schemas
├── nginx/                  # Nginx configuration
└── docker-compose.yml      # Docker services
```

## 🎯 Key Features

### For Candidates
- Create detailed profiles with skills and preferences
- Browse AI-recommended internships
- Track application status
- View match scores and analytics

### For Companies
- Post internship opportunities
- Review candidate applications
- Access AI-powered candidate matching
- Manage hiring pipeline

### For Administrators
- System-wide analytics and monitoring
- User management and role assignment
- AI algorithm configuration
- Performance metrics and reporting

## 🔧 Development

### Backend Development
```bash
cd backend
python app.py                    # Start development server
python -m pytest                # Run tests
flake8 app/                     # Check code style
```

### Frontend Development
```bash
cd frontend
npm start                       # Start development server
npm test                        # Run tests
npm run build                   # Build for production
npm run lint                    # Check code style
```

## 🐳 Docker Deployment

```bash
# Start all services
docker-compose up -d

# Start specific services
docker-compose up -d postgres redis

# View logs
docker-compose logs -f
```

## 📊 API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `POST /api/auth/refresh` - Token refresh

### Candidates
- `GET /api/candidates/profile` - Get profile
- `POST /api/candidates/profile` - Create profile
- `PUT /api/candidates/profile` - Update profile

### Companies
- `GET /api/companies/profile` - Get company profile
- `POST /api/companies/internships` - Create internship

### Admin
- `GET /api/admin/dashboard` - Admin dashboard
- `GET /api/admin/users` - User management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🏆 SIH 2025

This project is developed for Smart India Hackathon 2025, focusing on revolutionizing internship matchmaking through AI/ML technology.

## 📞 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

---

**Built with ❤️ for SIH 2025**