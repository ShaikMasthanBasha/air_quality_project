# Air Quality Monitoring System

This project provides multiple implementations for monitoring air quality using different hardware platforms. It includes a web-based dashboard to visualize air quality metrics in real-time.

## Available Implementations

1. **Arduino Uno**
   - Located in [/arduino_uno_implementation](cci:7://file:///home/indra_reddy/Downloads/air_quality_basic_project-main/arduino_uno_implementation:0:0-0:0)
   - Uses USB serial communication
   - Supports MQ-135, DHT11, and PM2.5 sensors
   - [View Arduino Uno README](arduino_uno_implementation/README.md)

2. **ESP32**
   - File: [esp32_implementation.cpp](cci:7://file:///home/indra_reddy/Downloads/air_quality_basic_project-main/esp32_implementation.cpp:0:0-0:0)
   - Uses WiFi for wireless communication
   - Built-in web server

3. **Raspberry Pi**
   - File: [raspberry_implementation.py](cci:7://file:///home/indra_reddy/Downloads/air_quality_basic_project-main/raspberry_implementation.py:0:0-0:0)
   - Python-based implementation
   - Can be used as a central server

## Web Dashboard

The project includes a React-based web dashboard located in the root directory. To get started with the web interface:

```bash
# Install dependencies
npm install

# Start the development server
npm start
