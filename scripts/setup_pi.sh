#!/bin/bash

# Care Companion - Raspberry Pi Setup Script
# This script sets up the Raspberry Pi 4 for the Care Companion project

echo "🏥 Setting up Care Companion on Raspberry Pi 4..."

# Update system packages
echo "📦 Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install Python 3 and pip
echo "🐍 Installing Python 3 and pip..."
sudo apt install -y python3 python3-pip python3-venv python3-dev

# Install MySQL server
echo "🗄️ Installing MySQL server..."
sudo apt install -y mysql-server mysql-client libmysqlclient-dev

# Install Redis (for Celery and Channels)
echo "🔴 Installing Redis..."
sudo apt install -y redis-server

# Install additional dependencies
echo "📚 Installing additional dependencies..."
sudo apt install -y git curl wget build-essential

# Create project directory
echo "📁 Creating project directory..."
mkdir -p ~/care_companion
cd ~/care_companion

# Create virtual environment
echo "🔧 Creating virtual environment..."
python3 -m venv ~/venv_cc
source ~/venv_cc/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Configure MySQL
echo "⚙️ Configuring MySQL..."
sudo mysql -e "CREATE DATABASE IF NOT EXISTS care_companion;"
sudo mysql -e "CREATE USER IF NOT EXISTS 'cc_user'@'localhost' IDENTIFIED BY 'cc_password';"
sudo mysql -e "GRANT ALL PRIVILEGES ON care_companion.* TO 'cc_user'@'localhost';"
sudo mysql -e "FLUSH PRIVILEGES;"

# Create logs directory
echo "📝 Creating logs directory..."
mkdir -p logs

# Set up environment variables
echo "🔐 Setting up environment variables..."
cat > .env << EOF
SECRET_KEY=$(python3 -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')
DEBUG=False
DB_NAME=care_companion
DB_USER=cc_user
DB_PASSWORD=cc_password
DB_HOST=localhost
DB_PORT=3306
REDIS_URL=redis://localhost:6379
EOF

# Run Django migrations
echo "🗃️ Running Django migrations..."
python manage.py makemigrations
python manage.py migrate

# Create superuser
echo "👤 Creating superuser..."
python manage.py createsuperuser --noinput --username admin --email admin@carecompanion.local || true

# Collect static files
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput

# Set up systemd service
echo "🔧 Setting up systemd service..."
sudo tee /etc/systemd/system/care-companion.service > /dev/null << EOF
[Unit]
Description=Care Companion Django Application
After=network.target mysql.service redis.service

[Service]
Type=simple
User=pi
Group=pi
WorkingDirectory=/home/pi/care_companion
Environment=PATH=/home/pi/venv_cc/bin
ExecStart=/home/pi/venv_cc/bin/python manage.py runserver 0.0.0.0:8000
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

# Enable and start services
echo "🚀 Enabling and starting services..."
sudo systemctl daemon-reload
sudo systemctl enable care-companion
sudo systemctl enable redis-server
sudo systemctl enable mysql

# Start services
sudo systemctl start redis-server
sudo systemctl start mysql
sudo systemctl start care-companion

# Set up firewall (optional)
echo "🔥 Setting up firewall..."
sudo ufw allow 8000/tcp
sudo ufw allow 22/tcp
sudo ufw --force enable

# Create startup script
echo "📜 Creating startup script..."
cat > start_care_companion.sh << 'EOF'
#!/bin/bash
cd ~/care_companion
source ~/venv_cc/bin/activate
python manage.py runserver 0.0.0.0:8000
EOF

chmod +x start_care_companion.sh

# Create sensor simulation script
echo "🔬 Creating sensor simulation script..."
cat > simulate_sensors.py << 'EOF'
#!/usr/bin/env python3
"""
Sensor Data Simulation Script for Care Companion
This script simulates sensor data for testing purposes
"""

import os
import sys
import django
import random
import time
from datetime import datetime, timedelta

# Add the project directory to Python path
sys.path.append('/home/pi/care_companion')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'care_companion.settings')
django.setup()

from patients.models import Patient
from sensors.models import VitalReading, SensorType, SensorReading
from medications.models import MedicationReminder

def simulate_vital_reading(patient):
    """Simulate a vital reading for a patient"""
    temperature = round(random.uniform(36.0, 37.5), 1)
    pulse_rate = random.randint(60, 100)
    blood_pressure_systolic = random.randint(110, 140)
    blood_pressure_diastolic = random.randint(70, 90)
    oxygen_saturation = round(random.uniform(95.0, 100.0), 1)
    
    vital_reading = VitalReading.objects.create(
        patient=patient,
        temperature=temperature,
        pulse_rate=pulse_rate,
        blood_pressure_systolic=blood_pressure_systolic,
        blood_pressure_diastolic=blood_pressure_diastolic,
        oxygen_saturation=oxygen_saturation,
        is_manual=False
    )
    
    print(f"Created vital reading for {patient.full_name}: Temp={temperature}°C, Pulse={pulse_rate} BPM")
    return vital_reading

def main():
    """Main simulation function"""
    print("🔬 Starting sensor data simulation...")
    
    # Get or create a test patient
    patient, created = Patient.objects.get_or_create(
        patient_id='TEST001',
        defaults={
            'first_name': 'Test',
            'last_name': 'Patient',
            'date_of_birth': '1950-01-01',
            'gender': 'M',
            'emergency_contact': 'Emergency Contact',
            'emergency_phone': '123-456-7890',
        }
    )
    
    if created:
        print(f"Created test patient: {patient.full_name}")
    else:
        print(f"Using existing test patient: {patient.full_name}")
    
    # Simulate data for the last 7 days
    for days_ago in range(7):
        date = datetime.now().date() - timedelta(days=days_ago)
        
        # Create 3 readings per day (morning, afternoon, evening)
        for period in ['morning', 'afternoon', 'evening']:
            vital_reading = simulate_vital_reading(patient)
            # Update timestamp to the specific day and time
            if period == 'morning':
                hour = 8
            elif period == 'afternoon':
                hour = 14
            else:  # evening
                hour = 20
            
            vital_reading.timestamp = datetime.combine(date, datetime.min.time().replace(hour=hour))
            vital_reading.save()
    
    print("✅ Sensor data simulation completed!")

if __name__ == '__main__':
    main()
EOF

chmod +x simulate_sensors.py

echo ""
echo "🎉 Care Companion setup completed successfully!"
echo ""
echo "📋 Next steps:"
echo "1. Access the dashboard at: http://your-pi-ip:8000"
echo "2. Run sensor simulation: python simulate_sensors.py"
echo "3. Check logs: tail -f logs/django.log"
echo "4. Monitor services: sudo systemctl status care-companion"
echo ""
echo "🔧 Useful commands:"
echo "- Start service: sudo systemctl start care-companion"
echo "- Stop service: sudo systemctl stop care-companion"
echo "- Restart service: sudo systemctl restart care-companion"
echo "- View logs: sudo journalctl -u care-companion -f"
echo ""
echo "🏥 Care Companion is ready to monitor your health!"
