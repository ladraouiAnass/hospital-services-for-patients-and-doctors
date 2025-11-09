# 🏥 eHospital - Electronic Health Monitoring System

*Empowering healthcare through seamless digital connections and real-time monitoring.*

![Django](https://img.shields.io/badge/Django-5.1.6-092E20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-4-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
![Last Commit](https://img.shields.io/github/last-commit/yourusername/eHospital)
![Code Size](https://img.shields.io/github/languages/code-size/yourusername/eHospital)

## 📋 Table of Contents
- [Overview](#-overview)
- [Key Features](#-key-features)
- [Architecture & Design](#-architecture--design)
- [Technology Stack](#-technology-stack)
- [Screenshots](#-screenshots)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [API Endpoints](#-api-endpoints)
- [Database Schema](#-database-schema)
- [Contributing](#-contributing)
- [License](#-license)

## 🎯 Overview

**eHospital** is a comprehensive Electronic Health Monitoring System built with Django 5.1.6, designed to revolutionize healthcare management through real-time patient monitoring, seamless doctor-patient interactions, and intelligent health data analytics.

### 🌟 Why eHospital?

This project demonstrates advanced Django development patterns and healthcare domain expertise:

- **🔐 Advanced Authentication**: Custom user model with role-based access control (RBAC)
- **📊 Real-time Monitoring**: IoT integration with NodeMCU for live health data collection
- **🏥 Multi-tenant Architecture**: Separate dashboards for patients, doctors, and administrators
- **📧 Automated Communications**: Email notifications and consultation scheduling
- **🔍 Smart Search**: Advanced filtering and search capabilities for doctor discovery
- **📱 Responsive Design**: Mobile-first approach with Bootstrap 4 integration

## ✨ Key Features

### 👤 User Management
- **Custom User Model**: Extended AbstractUser with role-based permissions
- **Multi-role Support**: Patient, Doctor, and Admin roles with distinct capabilities
- **Secure Authentication**: Password reset with time-limited tokens
- **Profile Management**: Comprehensive user profiles with validation

### 🩺 Health Monitoring
- **Real-time Data Collection**: Integration with IoT devices (NodeMCU)
- **Vital Signs Tracking**: SpO2, heart rate, and temperature monitoring
- **Historical Analytics**: Trend analysis with interactive charts
- **Doctor Reviews**: Medical professional assessment of patient data

### 👨‍⚕️ Doctor Features
- **Patient Management**: Assign and manage multiple patients
- **Health Data Review**: Mark and comment on patient health records
- **Consultation Scheduling**: Video call integration with email notifications
- **Capacity Management**: Automatic patient assignment based on availability

### 🏥 Patient Features
- **Personal Dashboard**: Real-time health metrics visualization
- **Doctor Booking**: Search and book available doctors by specialty
- **Health History**: Complete medical record tracking
- **Consultation Requests**: Direct communication with assigned doctors

## 🏗️ Architecture & Design

### Django Best Practices Implemented

```python
# Custom User Model with Role-Based Access
class User(AbstractUser):
    USER_ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('patient', 'Patient'),
    )
    user_role = models.CharField(max_length=10, choices=USER_ROLE_CHOICES)
    is_approved = models.BooleanField(default=False)
```

### Design Patterns Used
- **Model-View-Template (MVT)**: Django's architectural pattern
- **Class-Based Views (CBV)**: Leveraging Django's generic views
- **Mixins**: Custom authentication and permission mixins
- **Signals**: Automated profile creation and data initialization
- **Manager Methods**: Custom querysets and business logic

### Security Features
- **CSRF Protection**: Built-in Django CSRF middleware
- **SQL Injection Prevention**: Django ORM parameterized queries
- **Password Validation**: Custom password strength requirements
- **Session Management**: Secure session handling
- **Permission Decorators**: Method-level access control

## 🛠️ Technology Stack

### Backend
- **Django 5.1.6**: Web framework
- **Python 3.8+**: Programming language
- **PostgreSQL**: Primary database
- **Django ORM**: Database abstraction layer

### Frontend
- **Bootstrap 4**: CSS framework
- **Chart.js**: Data visualization
- **jQuery**: JavaScript library
- **Crispy Forms**: Form rendering

### DevOps & Tools
- **Django Debug Toolbar**: Development debugging
- **Django CORS Headers**: Cross-origin resource sharing
- **Python-dotenv**: Environment variable management
- **Psycopg2**: PostgreSQL adapter

### IoT Integration
- **NodeMCU**: Microcontroller for health sensors
- **HTTP API**: Real-time data communication
- **JSON**: Data exchange format

## 📸 Screenshots

### Patient Dashboard
![Patient Dashboard](images/hospital1.png)
*Real-time health monitoring with interactive charts and vital signs tracking*

### Doctor Dashboard
![Doctor Dashboard](images/hospital2.png)
*Comprehensive patient management with health data review capabilities*

### Patient Profile Management
![Patient Profile](images/hospital3.png)
*Detailed patient information and medical history management*

### Doctor Booking System
![Doctor Booking](images/hospital4.png)
*Advanced search and booking system for finding specialized doctors*

### Health Data Analytics
![Health Analytics](images/hospital5.png)
*Interactive charts showing health trends and medical insights*

## 🚀 Installation

### Prerequisites
- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)
- Git

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/eHospital.git
   cd eHospital
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment setup**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Database setup**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Run development server**
   ```bash
   python manage.py runserver
   ```

Visit `http://localhost:8000` to access the application.

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Database Configuration
DB_NAME=ehospital_db
DB_USER=ehospital_user
DB_PASSWORD=your_secure_password
DB_HOST=localhost
DB_PORT=5432

# Email Configuration
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password
ADMIN_EMAIL=admin@ehospital.com
DEFAULT_FROM_EMAIL=noreply@ehospital.com

# Application Settings
MAX_PATIENTS_PER_DOCTOR=50
DEBUG=True
SECRET_KEY=your_secret_key_here
```

### Database Configuration

For PostgreSQL (recommended):
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST'),
        'PORT': os.getenv('DB_PORT'),
    }
}
```

## 📖 Usage

### User Roles and Permissions

#### Patients
- Register and complete profile
- View real-time health data
- Book appointments with doctors
- Receive consultation notifications

#### Doctors
- Manage assigned patients
- Review and comment on health data
- Schedule video consultations
- Send email notifications to patients

#### Administrators
- Approve doctor registrations
- Manage system-wide settings
- Monitor application usage
- Handle user support requests

### API Integration

#### NodeMCU Health Data Endpoint
```python
# Send user ID to NodeMCU device
POST /accounts/send-user-id/
{
    "user_id": 123
}
```

#### Health Data Collection
```python
# Automatic health data creation via signals
@receiver(post_save, sender=Patient)
def create_health_data(sender, instance, created, **kwargs):
    if created:
        PatientHealthData.objects.create(
            patient=instance,
            spo2=97.0,
            temperature=36.2,
            heart_rate=80
        )
```

## 🗄️ Database Schema

### Core Models

```python
# User Management
User (AbstractUser)
├── Patient (OneToOne)
│   ├── PatientHealthData (ForeignKey)
│   └── assigned_doctor (ForeignKey to Doctor)
└── Doctor (OneToOne)
    ├── patients (reverse ForeignKey)
    └── reviewed_data (reverse ForeignKey)

# Authentication & Security
PasswordReset
├── user (ForeignKey to User)
├── reset_id (UUID)
└── created_when (DateTime)
```

### Advanced Querysets

```python
# Efficient patient loading with prefetch
def get_queryset(self):
    return Patient.objects.filter(
        assigned_doctor=self.request.user.doctor
    ).prefetch_related(
        Prefetch('health_data',
            queryset=PatientHealthData.objects.order_by('-recorded_at'),
            to_attr='recent_health_data'
        )
    )
```

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test registration

# Run with coverage
coverage run --source='.' manage.py test
coverage report
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 style guidelines
- Write comprehensive tests
- Update documentation
- Use meaningful commit messages

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Django Software Foundation for the excellent framework
- Bootstrap team for the responsive CSS framework
- Chart.js contributors for data visualization
- Healthcare professionals who provided domain expertise

---

**Built with ❤️ by [Your Name]** - Demonstrating advanced Django development skills and healthcare domain knowledge.

*For questions or support, please open an issue or contact [your.email@example.com]*