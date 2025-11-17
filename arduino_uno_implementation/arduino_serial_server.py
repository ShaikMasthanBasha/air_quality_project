from flask import Flask, jsonify, render_template_string
import serial
import json
from threading import Lock
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Store the latest sensor data
sensor_data = {
    "pm25": 0,
    "pm10": 0,
    "co2": 0,
    "temperature": 0,
    "humidity": 0
}
data_lock = Lock()

# Serial port configuration
SERIAL_PORT = '/dev/ttyACM0'  # Default for Linux, change to 'COM3' for Windows or check your port
BAUD_RATE = 9600

# HTML template for the web interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Air Quality Monitor - Arduino Uno</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 1000px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .dashboard {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        .card {
            background: white;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        .value {
            font-size: 2.5em;
            font-weight: bold;
            margin: 10px 0;
        }
        .unit {
            color: #666;
        }
        .status {
            display: inline-block;
            width: 15px;
            height: 15px;
            border-radius: 50%;
            background-color: #4CAF50;
            margin-right: 5px;
        }
        .status.offline {
            background-color: #f44336;
        }
    </style>
</head>
<body>
    <h1>Air Quality Monitor <span id="connection-status"><span class="status"></span> <span id="status-text">Connected</span></span></h1>
    
    <div class="dashboard">
        <div class="card">
            <h2>PM2.5</h2>
            <div class="value" id="pm25">--</div>
            <div class="unit">μg/m³</div>
            <canvas id="pm25Chart"></canvas>
        </div>
        
        <div class="card">
            <h2>PM10</h2>
            <div class="value" id="pm10">--</div>
            <div class="unit">μg/m³</div>
            <canvas id="pm10Chart"></canvas>
        </div>
        
        <div class="card">
            <h2>CO₂</h2>
            <div class="value" id="co2">--</div>
            <div class="unit">ppm</div>
            <canvas id="co2Chart"></canvas>
        </div>
        
        <div class="card">
            <h2>Temperature</h2>
            <div class="value" id="temperature">--</div>
            <div class="unit">°C</div>
            <canvas id="tempChart"></canvas>
        </div>
        
        <div class="card">
            <h2>Humidity</h2>
            <div class="value" id="humidity">--</div>
            <div class="unit">%</div>
            <canvas id="humidityChart"></canvas>
        </div>
    </div>

    <script>
        // Initialize charts
        const chartConfig = {
            type: 'line',
            options: {
                responsive: true,
                animation: false,
                scales: { y: { beginAtZero: true } },
                elements: { point: { radius: 0 } },
                plugins: { legend: { display: false } }
            }
        };

        const charts = {
            pm25: new Chart(document.getElementById('pm25Chart'), {
                ...chartConfig,
                data: { labels: [], datasets: [{ data: [], borderColor: '#4CAF50' }] }
            }),
            pm10: new Chart(document.getElementById('pm10Chart'), {
                ...chartConfig,
                data: { labels: [], datasets: [{ data: [], borderColor: '#2196F3' }] }
            }),
            co2: new Chart(document.getElementById('co2Chart'), {
                ...chartConfig,
                data: { labels: [], datasets: [{ data: [], borderColor: '#9C27B0' }] }
            }),
            temperature: new Chart(document.getElementById('tempChart'), {
                ...chartConfig,
                data: { labels: [], datasets: [{ data: [], borderColor: '#F44336' }] }
            }),
            humidity: new Chart(document.getElementById('humidityChart'), {
                ...chartConfig,
                data: { labels: [], datasets: [{ data: [], borderColor: '#00BCD4' }] }
            })
        };

        // Update data function
        function updateData(data) {
            const now = new Date().toLocaleTimeString();
            
            // Update values
            Object.keys(data).forEach(key => {
                const element = document.getElementById(key);
                if (element) {
                    element.textContent = parseFloat(data[key]).toFixed(1);
                }
                
                // Update charts
                if (charts[key]) {
                    const chart = charts[key];
                    if (chart.data.labels.length >= 20) {
                        chart.data.labels.shift();
                        chart.data.datasets[0].data.shift();
                    }
                    chart.data.labels.push('');
                    chart.data.datasets[0].data.push(parseFloat(data[key]));
                    chart.update();
                }
            });
            
            // Update connection status
            document.querySelector('#status-text').textContent = 'Connected';
            document.querySelector('.status').classList.remove('offline');
            lastUpdate = Date.now();
        }

        // Check connection status
        let lastUpdate = Date.now();
        setInterval(() => {
            if (Date.now() - lastUpdate > 5000) { // 5 seconds without update
                document.querySelector('#status-text').textContent = 'Disconnected';
                document.querySelector('.status').classList.add('offline');
            }
        }, 1000);

        // Fetch data from server
        async function fetchData() {
            try {
                const response = await fetch('/data');
                const data = await response.json();
                updateData(data);
            } catch (error) {
                console.error('Error fetching data:', error);
            }
        }

        // Update data every 2 seconds
        setInterval(fetchData, 2000);
        fetchData(); // Initial fetch
    </script>
</body>
</html>
"""

def read_serial():
    global sensor_data
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        print(f"Connected to {SERIAL_PORT} at {BAUD_RATE} baud")
        
        while True:
            if ser.in_waiting > 0:
                try:
                    line = ser.readline().decode('utf-8').strip()
                    if line:
                        with data_lock:
                            sensor_data = json.loads(line)
                            print(f"Received: {sensor_data}")
                except json.JSONDecodeError as e:
                    print(f"Error decoding JSON: {e}")
                except Exception as e:
                    print(f"Error reading serial: {e}")
    except serial.SerialException as e:
        print(f"Could not open serial port {SERIAL_PORT}: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")
    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()

@app.route('/')
def index():
    return HTML_TEMPLATE

@app.route('/data')
def get_data():
    with data_lock:
        return jsonify(sensor_data)

if __name__ == '__main__':
    import threading
    # Start serial reader in a separate thread
    thread = threading.Thread(target=read_serial, daemon=True)
    thread.start()
    
    # Start Flask app
    print("Starting web server on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=False)
