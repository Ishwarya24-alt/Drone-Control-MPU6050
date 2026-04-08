# 🚀 Raspberry Pi IMU Data Logging & Web Server

## 📌 Project Overview

This project uses a **Raspberry Pi Zero W** with IMU sensors (MPU6050 / GY-271) to:

* 📊 Measure motion parameters
* 💾 Log data into CSV files
* 🌐 Host files on a web server
* 📥 Allow download via IP address

This setup is useful for **drone launch analysis, motion tracking, and sensor data logging**.

---

## 🎯 Parameters Measured

| Parameter           | Description                    | Range        |
| ------------------- | ------------------------------ | ------------ |
| Angle (Pitch, Roll) | Tilt of device                 | 0° – 25°     |
| Acceleration        | Linear acceleration            | 0 – 200 m/s² |
| Velocity            | Integrated acceleration        | 0 – 60 m/s   |
| Max Velocity        | Peak velocity reached          | 0 – 60 m/s   |
| Jerk                | Rate of change of acceleration | 0 – 30       |

⏱ Sampling Rate: **~15 samples per second**

---

## 🧠 How It Works

1. Sensor reads raw IMU data via I2C
2. Gravity is removed using tilt calculation
3. Data is filtered (noise reduction)
4. Velocity is computed using integration
5. Jerk is calculated as change in acceleration
6. Data is stored in CSV
7. Files are served via HTTP

---

## 🔌 Hardware Required

* Raspberry Pi Zero W
* MPU6050 (Accelerometer + Gyroscope)
* GY-271 (Magnetometer - optional)
* Jumper wires
* Power supply

---

## 🔧 Wiring Connections (MPU6050)

| MPU6050 | Raspberry Pi  |
| ------- | ------------- |
| VCC     | 3.3V          |
| GND     | GND           |
| SDA     | GPIO2 (Pin 3) |
| SCL     | GPIO3 (Pin 5) |

---

## ⚙️ Setup Instructions

### 1️⃣ Enable I2C

```bash
sudo raspi-config
```

Go to:

```
Interface Options → I2C → Enable
```

---

### 2️⃣ Install Dependencies

```bash
sudo apt update
sudo apt install python3-pip -y
pip3 install smbus2
```

---

### 3️⃣ Verify Sensor

```bash
i2cdetect -y 1
```

Expected output:

```
0x68 (MPU6050)
---

### Features

* 📂 View files in browser
* 📥 Download CSV files
* ⚡ No additional libraries required



---

## ⚠️ Limitations

* Velocity may drift over time
* No GPS fusion (approximate velocity)
* Noise present in jerk values
* Browser on Pi Zero W is slow

---

## 🚀 Future Improvements

* 📊 Live web dashboard (graphs)
* 🔐 Authentication for file access
* 🌍 Remote internet access
* 📡 Real-time streaming
* 🧠 Sensor fusion (Kalman filter)

---

## 🎯 Applications

* Drone launch analysis
* Motion tracking systems
* Embedded IoT data logging
* Robotics experiments

---

## 🧑‍💻 Author

Ishwarya Peddakasu

---

## ✅ Final Outcome

✔ Sensor data logging
✔ CSV storage
✔ Web-based file access
✔ Real-time monitoring

---

## 🔥 Summary

This project demonstrates a **complete embedded + IoT pipeline**:

```
Sensor → Processing → Storage → Web Access
```

---
