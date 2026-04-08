#  Drone Control using MPU6050 (Raspberry Pi Zero)

## 📌 Project Overview
This project uses a Raspberry Pi Zero W and MPU6050 sensor to detect motion and orientation for drone control.

## ⚙️ Working Principle
The MPU6050 provides acceleration data along X, Y, and Z axes. Using this data, pitch and roll angles are calculated to determine device tilt.

Gravity components are removed from the raw data to obtain actual motion acceleration. A low-pass filter is applied to reduce noise and smooth the signal.

The filtered acceleration is integrated over time to estimate velocity, and further processed to calculate jerk (rate of change of acceleration).

## 📊 Output
All computed values — acceleration, orientation, velocity, and jerk — are stored in a CSV file for analysis.

## 🎯 Applications
- Drone control systems  
- Motion tracking  
- Gesture-based control  

## 🚀 Features
- Real-time motion sensing  
- Pitch & roll calculation  
- Noise filtering  
- Velocity estimation  
- Jerk analysis  
- Data logging  