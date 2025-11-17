#include <WiFi.h>
#include <WebServer.h>
#include <DHT.h>
// WiFi credentials
const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
// Pin definitions
#define MQ135_PIN 34
#define DHT_PIN 4
#define PM25_PIN 35
#define PM25_LED_PIN 25
// Sensor initialization
DHT dht(DHT_PIN, DHT11);
WebServer server(80);
// Global variables
float pm25 = 0;
float pm10 = 0;
float co2 = 0;
float temperature = 0;
float humidity = 0;
// HTML page
const char webpage[] PROGMEM = R"=====(
<!DOCTYPE html>
<html>
<head>
<title>Air Quality Monitor</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {
font-family: Arial, sans-serif;
margin: 0;
padding: 20px;
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}
.container {
max-width: 1200px;
margin: 0 auto;
background: white;border-radius: 10px;
padding: 30px;
box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}
h1 {
color: #333;
text-align: center;
margin-bottom: 10px;
}
.location {
text-align: center;
color: #666;
margin-bottom: 30px;
}
.cards {
display: grid;
grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
gap: 20px;
margin-bottom: 30px;
}
.card {
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
color: white;
padding: 20px;
border-radius: 10px;
box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}
.card h3 {
margin: 0 0 10px 0;
font-size: 16px;
opacity: 0.9;
}
.card .value {
font-size: 36px;
font-weight: bold;
margin: 10px 0;
}
.card .unit {
font-size: 14px;
opacity: 0.8;
}
.status {
text-align: center;
padding: 20px;border-radius: 10px;
font-size: 24px;
font-weight: bold;
margin: 20px 0;
}
.good { background-color: #4CAF50; color: white; }
.moderate { background-color: #FFC107; color: white; }
.unhealthy { background-color: #FF5722; color: white; }
.timestamp {
text-align: center;
color: #666;
font-size: 14px;
margin-top: 20px;
}
</style>
<script>
function updateData() {
fetch('/data')
.then(response => response.json())
.then(data => {
document.getElementById('pm25').textContent = data.pm25;
document.getElementById('pm10').textContent = data.pm10;
document.getElementById('co2').textContent = data.co2;
document.getElementById('temp').textContent = data.temperature;
document.getElementById('humidity').textContent = data.humidity;
document.getElementById('timestamp').textContent = 'Last updated: ' + new Date().toLocaleString();
// Update status
let status = document.getElementById('status');
if (data.pm25 < 30) {
status.className = 'status good';
status.textContent = 'Air Quality: GOOD';
} else if (data.pm25 < 60) {
status.className = 'status moderate';
status.textContent = 'Air Quality: MODERATE';
} else {
status.className = 'status unhealthy';
status.textContent = 'Air Quality: UNHEALTHY';
}
});
}
setInterval(updateData, 3000);
window.onload = updateData;</script>
</head>
<body>
<div class="container">
<h1>Air Quality Monitoring System</h1>
<div class="location">Tirupati & Chittoor, Andhra Pradesh</div>
<div id="status" class="status good">Air Quality: GOOD</div>
<div class="cards">
<div class="card">
<h3>PM2.5</h3>
<div class="value" id="pm25">--</div>
<div class="unit">μg/m³</div>
</div>
<div class="card">
<h3>PM10</h3>
<div class="value" id="pm10">--</div>
<div class="unit">μg/m³</div>
</div>
<div class="card">
<h3>CO2</h3>
<div class="value" id="co2">--</div>
<div class="unit">ppm</div>
</div>
<div class="card">
<h3>Temperature</h3>
<div class="value" id="temp">--</div>
<div class="unit">°C</div>
</div>
<div class="card">
<h3>Humidity</h3>
<div class="value" id="humidity">--</div>
<div class="unit">%</div>
</div>
</div>
<div class="timestamp" id="timestamp">Connecting...</div>
</div>
</body></html>
)=====";
void setup() {
Serial.begin(115200);
// Initialize sensors
dht.begin();
pinMode(PM25_LED_PIN, OUTPUT);
// Connect to WiFi
Serial.println("Connecting to WiFi...");
WiFi.begin(ssid, password);
while (WiFi.status() != WL_CONNECTED) {
delay(500);
Serial.print(".");
}
Serial.println("\nWiFi connected");
Serial.print("IP address: ");
Serial.println(WiFi.localIP());
// Setup web server routes
server.on("/", handleRoot);
server.on("/data", handleData);
server.begin();
Serial.println("HTTP server started");
}
void loop() {
server.handleClient();
readSensors();
delay(100);
}
void handleRoot() {
server.send(200, "text/html", webpage);
}
void handleData() {
String json = "{";
json += "\"pm25\":" + String(pm25, 1) + ",";json += "\"pm10\":" + String(pm10, 1) + ",";
json += "\"co2\":" + String(co2, 0) + ",";
json += "\"temperature\":" + String(temperature, 1) + ",";
json += "\"humidity\":" + String(humidity, 1);
json += "}";
server.send(200, "application/json", json);
}
void readSensors() {
// Read DHT11
temperature = dht.readTemperature();
humidity = dht.readHumidity();
// Read MQ-135 (CO2)
int mq135_value = analogRead(MQ135_PIN);
co2 = map(mq135_value, 0, 4095, 400, 2000); // Calibration needed
// Read PM2.5 sensor
digitalWrite(PM25_LED_PIN, LOW);
delayMicroseconds(280);
int pm_value = analogRead(PM25_PIN);
delayMicroseconds(40);
digitalWrite(PM25_LED_PIN, HIGH);
// Convert to μg/m³
float voltage = pm_value * (3.3 / 4095.0);
pm25 = (0.17 * voltage - 0.1) * 1000; // Calibration formula
pm10 = pm25 * 1.5; // Approximate ratio
// Validate readings
if (isnan(temperature)) temperature = 0;
if (isnan(humidity)) humidity = 0;
if (pm25 < 0) pm25 = 0;
if (pm10 < 0) pm10 = 0;
// Print to serial for debugging
Serial.printf("PM2.5: %.1f, PM10: %.1f, CO2: %.0f, Temp: %.1f, Humidity: %.1f\n",
pm25, pm10, co2, temperature, humidity);
}

