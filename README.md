# 📡 ESP32 Sensor Monitoring System

This project is an IoT monitoring system using ESP32 to collect sensor data (temperature, measurements) and send it to a Node.js server.

## 🔌 Hardware Wiring

Connect the components to the ESP32 as follows:

| Component              | ESP32 Pin | Sensor Pin / Note  |
| :--------------------- | :-------- | :----------------- |
| **Temperature Sensor** | `GND`     | GND (-)            |
|                        | `3V3`     | VCC (+)            |
|                        | `D14`     | Data               |
| **Measurement Sensor** | `GND`     | GND (-)            |
|                        | `Vin`     | VCC (+)            |
|                        | `D5`      | Trigger / Signal 1 |
|                        | `D18`     | Echo / Signal 2    |
| **Buzzer**             | `GND`     | GND (-)            |
|                        | `D25`     | Signal (I/O)       |

[Image of ESP32 pinout diagram]

---

## 🚀 Installation & Setup

The project is divided into two parts: the **Server** (backend) and the **ESP32** (firmware).

### 1. Server Setup (Node.js)

The server receives and processes data from the ESP32.

1. Navigate to the server directory:

   ```bash
   cd server
   ```

2. Install dependencies:

   ```bash
   npm install
   ```

3. Start the server in development mode:
   ```bash
   npm run start:dev
   ```

> The server should now be running. Check the terminal output for the port number (e.g., running on port 8888).

### 2. ⚙️ Configuration (Important)

For the system to work correctly, you must configure the Server IP and assign a unique Location for every ESP32 board.

1. Get Host IP Address.
   To allow the ESP32 to connect to your local server, you need your computer's local IP address.
   ```bash
   ipconfig getifaddr en0
   ```
   > (Copy the output IP address, e.g., 192.168.1.15)

### 3. ESP32 Setup (Firmware)

Use the automated script to flash the code onto the ESP32 board.

1. Connect your ESP32 to the computer via USB.

2. Navigate to the ESP directory:
   ```bash
   cd esp
   ```
3. Make the deployment script executable (run this only once):
   ```bash
   chmod +x deploy.sh
   ./deploy.sh
   ```
