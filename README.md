# 🏥 Care Companion - Health Monitoring Dashboard

A comprehensive healthcare monitoring system built with Django and designed for Raspberry Pi 4. Care Companion provides real-time health monitoring, medication reminders, emergency alerts, and a beautiful web dashboard.

## 🌟 Features

### Core Functionality
- **Real-time Health Monitoring**: Temperature, pulse rate, blood pressure, oxygen saturation
- **Medication Management**: Automated reminders and compartment control
- **Emergency Alerts**: Panic button and SOS system
- **Safety Detection**: Gas leak and fire detection
- **Mobility**: Autonomous movement with obstacle avoidance
- **Communication**: Voice interface and patient-caregiver interaction

### Dashboard Features
- **Beautiful UI**: Light, vibrant, and professional design
- **Real-time Updates**: Live vital signs monitoring
- **Interactive Charts**: Health trends visualization with Chart.js
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Quick Actions**: Simulate data, trigger alerts, control hardware

## 🛠️ Technology Stack

- **Backend**: Django 4.2.7 with Django REST Framework
- **Database**: MySQL 8.0
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5, Chart.js
- **Real-time**: Django Channels with WebSocket support
- **Task Queue**: Celery with Redis
- **Hardware**: Raspberry Pi 4 with multiple sensors

## 📋 Prerequisites

- Python 3.8+
- MySQL 8.0+
- Redis
- Git

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd care-companion
```

### 2. Set Up Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
cp env.example .env
# Edit .env with your database credentials
```

### 5. Set Up Database
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 6. Run the Server
```bash
python manage.py runserver
```

Visit `http://localhost:8000` to access the dashboard.

## 🍓 Raspberry Pi Setup

For Raspberry Pi 4 deployment, use the provided setup script:

```bash
chmod +x scripts/setup_pi.sh
./scripts/setup_pi.sh
```

This script will:
- Install all required packages
- Set up MySQL and Redis
- Configure the Django application
- Create systemd services
- Set up the web server

## 📊 Database Schema

### Core Models
- **Patient**: Patient information and profiles
- **Caregiver**: Caregiver information and relationships
- **VitalReading**: Real-time vital signs data
- **Medication**: Medication information and schedules
- **MedicationReminder**: Individual medication reminders
- **EmergencyAlert**: Emergency alerts and SOS signals
- **HealthLog**: Daily health logs and summaries

## 🔌 API Endpoints

### Patients
- `GET /api/patients/` - List all patients
- `GET /api/patients/{id}/vitals/` - Get patient vitals
- `GET /api/patients/{id}/health-log/` - Get health logs

### Sensors
- `GET /api/sensors/latest-vitals/` - Get latest vital readings
- `POST /api/sensors/simulate-data/` - Simulate sensor data
- `GET /api/sensors/readings/` - Get sensor readings

### Medications
- `GET /api/medications/today-reminders/` - Get today's reminders
- `POST /api/medications/mark-taken/` - Mark medication as taken
- `POST /api/medications/schedule-reminders/` - Schedule reminders

### Alerts
- `GET /api/alerts/emergency-alerts/` - Get emergency alerts
- `POST /api/alerts/trigger-panic/` - Trigger panic alert
- `POST /api/alerts/acknowledge-alert/` - Acknowledge alert

### Dashboard
- `GET /api/overview/` - Get dashboard overview
- `GET /api/vitals-chart/` - Get vitals chart data
- `GET /api/medication-reminders/` - Get medication reminders
- `GET /api/alerts-summary/` - Get alerts summary

## 🎨 UI Components

### Dashboard Layout
- **Header**: Care Companion branding and patient selection
- **Vital Signs Grid**: Real-time health metrics with status indicators
- **Health Trends Chart**: Interactive Chart.js visualization
- **Quick Actions**: Hardware control and simulation buttons
- **Medications Panel**: Today's medication schedule
- **Alerts Panel**: Active alerts and notifications

### Design Features
- **Gradient Backgrounds**: Modern gradient color schemes
- **Card-based Layout**: Clean, organized information display
- **Status Indicators**: Color-coded health status
- **Responsive Design**: Mobile-first approach
- **Smooth Animations**: Hover effects and transitions
- **Professional Typography**: Clean, readable fonts

## 🔧 Hardware Integration

### Sensors
- **Temperature**: MLX90614 or DS18B20
- **Pulse Rate**: Amped SEN31 pulse sensor
- **Gas Detection**: MQ-2 or MQ-135
- **Flame Detection**: KY026 IR flame sensor
- **Ultrasonic**: HC-SR04 for obstacle detection

### Actuators
- **DC Motors**: TT Gear Motors for mobility
- **Servo Motors**: SG90/MG90S for medicine compartments
- **Display**: 16x2 LCD or 3.5" TFT
- **Buzzer**: Passive/Active buzzer module
- **Camera**: Raspberry Pi Camera Module

## 📱 Mobile App Integration

The system is designed to work with mobile apps through:
- REST API endpoints
- WebSocket connections for real-time updates
- Push notifications
- Bluetooth connectivity

## 🔒 Security Features

- **Authentication**: Django's built-in user authentication
- **CORS Protection**: Configured for specific origins
- **Input Validation**: Comprehensive data validation
- **SQL Injection Protection**: Django ORM protection
- **XSS Protection**: Template auto-escaping

## 📈 Monitoring and Logging

- **Health Metrics**: Continuous monitoring of vital signs
- **Alert System**: Multi-level alert system
- **Data Logging**: Comprehensive data storage
- **Performance Monitoring**: System performance tracking
- **Error Logging**: Detailed error logging

## 🚀 Deployment

### Production Deployment
1. Set `DEBUG=False` in settings
2. Configure production database
3. Set up reverse proxy (Nginx)
4. Configure SSL certificates
5. Set up monitoring and backups

### Docker Deployment
```bash
docker-compose up -d
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

## 🎯 Roadmap

- [ ] Mobile app development
- [ ] AI-powered health insights
- [ ] Voice command integration
- [ ] Multi-language support
- [ ] Advanced analytics
- [ ] Integration with medical devices

---

**Care Companion** - Your Health Guardian at Home 🏥💙








