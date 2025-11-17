# Air Quality Monitoring System

This project provides multiple implementations for monitoring air quality using different hardware platforms. It includes a web-based dashboard to visualize air quality metrics in real-time.

## Available Implementations

1. **Arduino Uno**
   - Located in `/arduino_uno_implementation`
   - Uses USB serial communication
   - Supports MQ-135, DHT11, and PM2.5 sensors
   - [View Arduino Uno README](arduino_uno_implementation/README.md)

2. **ESP32**
   - File: `esp32_implementation.cpp`
   - Uses WiFi for wireless communication
   - Built-in web server

3. **Raspberry Pi**
   - File: `raspberry_implementation.py`
   - Python-based implementation
   - Can be used as a central server

## Web Dashboard

The project includes a React-based web dashboard located in the root directory. To get started with the web interface:

```bash
# Install dependencies
npm install

# Start the development server
npm start
```

## Available Scripts

In the project directory, you can run:

### `npm start`

Runs the app in the development mode.\
Open [http://localhost:3000](http://localhost:3000) to view it in your browser.

The page will reload when you make changes.\
You may also see any lint errors in the console.

### `npm test`

Launches the test runner in the interactive watch mode.\
See the section about [running tests](https://facebook.github.io/create-react-app/docs/running-tests) for more information.

### `npm run build`

Builds the app for production to the `build` folder.\
It correctly bundles React in production mode and optimizes the build for the best performance.

The build is minified and the filenames include the hashes.\
Your app is ready to be deployed!

See the section about [deployment](https://facebook.github.io/create-react-app/docs/deployment) for more information.

### `npm run eject`

**Note: this is a one-way operation. Once you `eject`, you can't go back!**

If you aren't satisfied with the build tool and configuration choices, you can `eject` at any time. This command will remove the single build dependency from your project.

Instead, it will copy all the configuration files and the transitive dependencies (webpack, Babel, ESLint, etc) right into your project so you have full control over them. All of the commands except `eject` will still work, but they will point to the copied scripts so you can tweak them. At this point you're on your own.

You don't have to ever use `eject`. The curated feature set is suitable for small and middle deployments, and you shouldn't feel obligated to use this feature. However we understand that this tool wouldn't be useful if you couldn't customize it when you are ready for it.

## Hardware Requirements

### Arduino Uno Implementation
- Arduino Uno
- MQ-135 Gas Sensor (CO2)
- DHT11 Temperature & Humidity Sensor
- PM2.5 Dust Sensor
- Jumper wires and breadboard

### ESP32 Implementation
- ESP32 Development Board
- Compatible sensors (check esp32_implementation.cpp for details)

## Getting Started

1. Choose your preferred hardware platform
2. Follow the specific setup instructions in the respective implementation directory
3. Start the web dashboard
4. Access the dashboard in your browser

## Documentation

- [Arduino Uno Documentation](arduino_uno_implementation/README.md)
- [Create React App Documentation](https://facebook.github.io/create-react-app/docs/getting-started)
- [React Documentation](https://reactjs.org/)

## Troubleshooting

### Arduino Uno
- **No data on the web interface**: Check the serial port configuration in `arduino_serial_server.py`
- **Sensor readings are incorrect**: Verify the wiring and sensor connections
- **Permission denied on serial port**: On Linux, add your user to the `dialout` group:
  ```bash
  sudo usermod -a -G dialout $USER
  ```
  Then log out and log back in.

### Web Interface
- If the dashboard doesn't update, check the browser's developer console for errors
- Ensure the backend server is running and accessible
- Verify CORS settings if accessing from a different domain

## License

This project is open source and available under the MIT License.
