#!/usr/bin/env python3
"""
Real Sensor Data Reader for Care Companion
This script reads actual sensor data from Raspberry Pi GPIO pins
"""

import time
import json
import requests
import logging
from datetime import datetime
import RPi.GPIO as GPIO
import board
import busio
import adafruit_mlx90614
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn

# Configure logging
logging.basicConfig(
    filename='logs/sensor.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class SensorReader:
    def __init__(self, server_url="http://localhost:8000"):
        self.server_url = server_url
        self.patient_id = "PAT001"  # Default patient ID
        
        # Initialize I2C bus
        self.i2c = busio.I2C(board.SCL, board.SDA)
        
        # Initialize sensors
        self.setup_temperature_sensor()
        self.setup_analog_sensors()
        self.setup_digital_sensors()
    
    def setup_temperature_sensor(self):
        """Initialize MLX90614 temperature sensor"""
        try:
            self.temp_sensor = adafruit_mlx90614.MLX90614(self.i2c)
            logging.info("Temperature sensor initialized")
        except Exception as e:
            logging.error(f"Temperature sensor error: {e}")
            self.temp_sensor = None
    
    def setup_analog_sensors(self):
        """Initialize analog sensors (Pulse, Gas)"""
        try:
            self.ads = ADS.ADS1115(self.i2c)
            # Pulse sensor on channel 0
            self.pulse_channel = AnalogIn(self.ads, ADS.P0)
            # Gas sensor on channel 1
            self.gas_channel = AnalogIn(self.ads, ADS.P1)
            logging.info("Analog sensors initialized")
        except Exception as e:
            logging.error(f"Analog sensors error: {e}")
            self.ads = None
    
    def setup_digital_sensors(self):
        """Initialize digital sensors (Flame, Ultrasonic)"""
        try:
            # Flame sensor pin
            self.flame_pin = 18
            # Ultrasonic trigger and echo pins
            self.ultrasonic_trigger = 23
            self.ultrasonic_echo = 24
            
            GPIO.setmode(GPIO.BCM)
            GPIO.setup(self.flame_pin, GPIO.IN)
            GPIO.setup(self.ultrasonic_trigger, GPIO.OUT)
            GPIO.setup(self.ultrasonic_echo, GPIO.IN)
            
            logging.info("Digital sensors initialized")
        except Exception as e:
            logging.error(f"Digital sensors error: {e}")
    
    def read_temperature(self):
        """Read temperature from MLX90614"""
        try:
            if self.temp_sensor:
                temp = self.temp_sensor.object_temperature
                return round(temp, 1)
        except Exception as e:
            logging.error(f"Temperature reading error: {e}")
        return None
    
    def read_pulse_rate(self):
        """Read pulse rate from pulse sensor"""
        try:
            if self.ads:
                # Read analog value and convert to BPM
                # This is a simplified conversion - real implementation would be more complex
                raw_value = self.pulse_channel.value
                # Convert to BPM (this is a placeholder calculation)
                bpm = int((raw_value / 65535) * 100) + 60  # Scale to 60-160 BPM
                return max(60, min(160, bpm))  # Clamp to reasonable range
        except Exception as e:
            logging.error(f"Pulse reading error: {e}")
        return None
    
    def read_gas_level(self):
        """Read gas level from MQ-2 sensor"""
        try:
            if self.ads:
                raw_value = self.gas_channel.value
                # Convert to PPM (parts per million)
                gas_level = (raw_value / 65535) * 1000  # Scale to 0-1000 PPM
                return round(gas_level, 2)
        except Exception as e:
            logging.error(f"Gas reading error: {e}")
        return None
    
    def read_flame_detected(self):
        """Read flame detection from KY026 sensor"""
        try:
            flame_detected = GPIO.input(self.flame_pin)
            return bool(flame_detected)
        except Exception as e:
            logging.error(f"Flame reading error: {e}")
        return False
    
    def read_ultrasonic_distance(self):
        """Read distance from HC-SR04 ultrasonic sensor"""
        try:
            # Send trigger pulse
            GPIO.output(self.ultrasonic_trigger, True)
            time.sleep(0.00001)
            GPIO.output(self.ultrasonic_trigger, False)
            
            # Wait for echo
            while GPIO.input(self.ultrasonic_echo) == 0:
                pulse_start = time.time()
            
            while GPIO.input(self.ultrasonic_echo) == 1:
                pulse_end = time.time()
            
            # Calculate distance
            pulse_duration = pulse_end - pulse_start
            distance = (pulse_duration * 34300) / 2  # Speed of sound in cm/s
            return round(distance, 2)
        except Exception as e:
            logging.error(f"Ultrasonic reading error: {e}")
        return None
    
    def collect_sensor_data(self):
        """Collect data from all sensors"""
        data = {
            'patient_id': self.patient_id,
            'temperature': self.read_temperature(),
            'pulse_rate': self.read_pulse_rate(),
            'gas_level': self.read_gas_level(),
            'flame_detected': self.read_flame_detected(),
            'ultrasonic_distance': self.read_ultrasonic_distance(),
            'timestamp': datetime.now().isoformat()
        }
        
        logging.info(f"Collected sensor data: {data}")
        return data
    
    def send_to_server(self, data):
        """Send sensor data to Django server"""
        try:
            url = f"{self.server_url}/api/sensors/simulate-data/"
            response = requests.post(url, json=data, timeout=10)
            
            if response.status_code == 200:
                logging.info("Data sent successfully to server")
                return True
            else:
                logging.error(f"Server error: {response.status_code}")
                return False
        except Exception as e:
            logging.error(f"Network error: {e}")
            return False
    
    def run_continuous_monitoring(self, interval=30):
        """Run continuous sensor monitoring"""
        logging.info("Starting continuous sensor monitoring...")
        
        while True:
            try:
                # Collect sensor data
                sensor_data = self.collect_sensor_data()
                
                # Send to server
                if self.send_to_server(sensor_data):
                    print(f"✅ Data sent: {sensor_data}")
                else:
                    print(f"❌ Failed to send data: {sensor_data}")
                
                # Wait for next reading
                time.sleep(interval)
                
            except KeyboardInterrupt:
                logging.info("Monitoring stopped by user")
                break
            except Exception as e:
                logging.error(f"Monitoring error: {e}")
                time.sleep(5)  # Wait before retrying
    
    def cleanup(self):
        """Cleanup GPIO pins"""
        GPIO.cleanup()
        logging.info("GPIO cleanup completed")

if __name__ == "__main__":
    # Create sensor reader
    reader = SensorReader()
    
    try:
        # Run continuous monitoring
        reader.run_continuous_monitoring(interval=30)  # Read every 30 seconds
    finally:
        # Cleanup
        reader.cleanup()
