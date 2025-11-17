# Arduino Uno Air Quality Monitor

This directory contains the Arduino Uno implementation of the Air Quality Monitoring System. Unlike the ESP32 version, this implementation uses a wired USB connection to send sensor data to a computer, which then serves the web interface.

## Hardware Requirements

- Arduino Uno
- MQ-135 Gas Sensor (for CO2)
- DHT11 Temperature & Humidity Sensor
- PM2.5 Dust Sensor
- Jumper wires
- Breadboard

## Pin Connections

| Sensor      | Arduino Pin |
|-------------|-------------|
| MQ-135     | A0          |
| DHT11      | 2           |
| PM2.5 LED   | 3           |
| PM2.5 Data  | A1          |

## Setup Instructions

### 1. Install Required Libraries

Install the following Arduino library using the Library Manager:
- DHT sensor library by Adafruit

### 2. Upload the Arduino Sketch

1. Open `arduino_uno_implementation.ino` in the Arduino IDE
2. Select your Arduino board (Arduino Uno) and the correct port
3. Click the Upload button

### 3. Set Up the Python Server

1. Install the required Python packages:
   ```
   pip install flask flask-cors pyserial
   ```

2. Run the Python server:
   ```
   python arduino_serial_server.py
   ```

   Note: On Linux, you might need to add your user to the `dialout` group to access the serial port:
   ```
   sudo usermod -a -G dialout $USER
   ```
   Then log out and log back in for the changes to take effect.

3. Open your web browser and go to: `http://localhost:5000`

## Troubleshooting

- **Serial port issues**: Check the correct port in `arduino_serial_server.py` (default is `/dev/ttyACM0` for Linux, change to `COM3` for Windows)
- **No data on the web interface**: Check the Arduino Serial Monitor to see if data is being sent
- **Sensor readings are 0 or incorrect**: Verify your wiring and sensor connections

## How It Works

1. The Arduino reads data from all sensors every 2 seconds
2. Data is sent as a JSON string over the USB serial connection
3. The Python server reads the serial data and stores the latest values
4. The web interface polls the server every 2 seconds for updates
5. Data is displayed in real-time with charts and current values

## License

This project is open source and available under the MIT License.
