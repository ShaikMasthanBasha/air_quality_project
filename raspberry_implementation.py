import time
import board
import adafruit_dht
import RPi.GPIO as GPIO
from flask import Flask, render_template, jsonify
import json
from datetime import datetime
# Initialize Flask app
app = Flask(__name__)
# Sensor setup
dht_sensor = adafruit_dht.DHT11(board.D4)
MQ135_PIN = 0 # MCP3008 channel
# Global data storage
sensor_data = {
'pm25': 0,
'pm10': 0,
'co2': 0,
'temperature': 0,
'humidity': 0,
'timestamp': ''
}
def read_sensors():
"""Read all sensor values"""
try:
# Read DHT11
temperature = dht_sensor.temperature
humidity = dht_sensor.humidity
# Read MQ-135 via ADC (requires MCP3008)
co2_value = read_adc(MQ135_PIN)
co2 = map_value(co2_value, 0, 1023, 400, 2000)
# Read PM2.5 sensor
pm25 = read_pm_sensor()
pm10 = pm25 * 1.5
# Update global data
sensor_data.update({
'pm25': round(pm25, 1),'pm10': round(pm10, 1),
'co2': round(co2, 0),
'temperature': round(temperature, 1),
'humidity': round(humidity, 1),
'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
})
except Exception as e:
print(f"Error reading sensors: {e}")
def read_pm_sensor():
"""Read PM2.5 sensor value"""
# Implementation for PM sensor reading
# Returns PM2.5 value in μg/m³
pass
def read_adc(channel):
"""Read analog value from MCP3008"""
# SPI communication with ADC
pass
@app.route('/')
def index():
"""Serve main dashboard page"""
return render_template('index.html')
@app.route('/data')
def get_data():
"""API endpoint for current sensor data"""
return jsonify(sensor_data)
@app.route('/history')
def get_history():
"""API endpoint for historical data"""
# Return last 24 hours of data
pass
def background_sensor_reading():
"""Background thread for continuous sensor reading"""
while True:
read_sensors()
time.sleep(30) # Read every 30 seconds
if __name__ == '__main__':# Start background sensor reading
import threading
sensor_thread = threading.Thread(target=background_sensor_reading)
sensor_thread.daemon = True
sensor_thread.start()
# Start web server
app.run(host='0.0.0.0', port=5000, debug=False)
