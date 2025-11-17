#include <DHT.h>

// Pin definitions
#define MQ135_PIN A0
#define DHT_PIN 2
#define PM25_PIN A1
#define PM25_LED_PIN 3

// Sensor initialization
DHT dht(DHT_PIN, DHT11);

// Global variables
float pm25 = 0;
float pm10 = 0;
float co2 = 0;
float temperature = 0;
float humidity = 0;

void setup() {
  Serial.begin(9600);
  while (!Serial) {
    ; // wait for serial port to connect
  }
  
  // Initialize sensors
  dht.begin();
  pinMode(PM25_LED_PIN, OUTPUT);
  pinMode(PM25_PIN, INPUT);
  pinMode(MQ135_PIN, INPUT);
  
  Serial.println("Arduino Air Quality Monitor - Serial Mode");
}

void loop() {
  static unsigned long lastUpdate = 0;
  if (millis() - lastUpdate > 2000) {  // Update every 2 seconds
    lastUpdate = millis();
    
    // Read all sensors
    readSensors();
    
    // Create JSON string
    String json = "{";
    json += "\"pm25\":" + String(pm25, 1) + ",";
    json += "\"pm10\":" + String(pm10, 1) + ",";
    json += "\"co2\":" + String(co2, 0) + ",";
    json += "\"temperature\":" + String(temperature, 1) + ",";
    json += "\"humidity\":" + String(humidity, 1);
    json += "}";
    
    // Send data over serial
    Serial.println(json);
  }
}

void readSensors() {
  // Read DHT11
  temperature = dht.readTemperature();
  humidity = dht.readHumidity();

  // Read MQ-135 (CO2)
  int mq135_value = analogRead(MQ135_PIN);
  co2 = map(mq135_value, 0, 1023, 400, 2000); // Calibration needed

  // Read PM2.5 sensor
  digitalWrite(PM25_LED_PIN, LOW);
  delayMicroseconds(280);
  int pm_value = analogRead(PM25_PIN);
  delayMicroseconds(40);
  digitalWrite(PM25_LED_PIN, HIGH);

  // Convert to μg/m³
  float voltage = pm_value * (5.0 / 1023.0);  // Arduino Uno uses 5V
  pm25 = (0.17 * voltage - 0.1) * 1000;      // Calibration formula
  pm10 = pm25 * 1.5;                         // Approximate ratio

  // Validate readings
  if (isnan(temperature)) temperature = 0;
  if (isnan(humidity)) humidity = 0;
  if (pm25 < 0) pm25 = 0;
  if (pm10 < 0) pm10 = 0;
}
