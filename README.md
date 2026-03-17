# Ambient Intelligence Hub

An end-to-end ambient monitoring platform that simulates smart-home sensors, processes real-time data through a hub API, and delivers intelligent insights via a live dashboard.

---

## 🚀 Overview

Ambient Intelligence Hub is designed to explore how **ambient sensors, home hubs, APIs, and dashboards** work together to create intelligent environments.

The system simulates real-world scenarios where sensors continuously send environmental data, which is processed, analyzed, and visualized in real time.

---

## 🧠 Key Features

- 📡 Simulated ambient sensors (temperature, humidity, motion, air quality)
- 🔗 SDK-style client for sensor-to-API communication
- ⚡ FastAPI backend for real-time ingestion and processing
- 🗄️ SQLite database for time-series storage
- 📊 Streamlit dashboard for live visualization
- 🚨 Rule-based alert engine with severity levels
- 🏠 Room health scoring system
- 🟢 Device activity monitoring (active/stale)
- 💡 AI-style insight generation
- ⚠️ Overall home risk classification (Normal / Warning / Critical)

---

## 🏗️ Architecture

Sensor Simulator
->
Hub Client (SDK-style)
->
FastAPI Backend
->
SQLite Database
->
Streamlit Dashboard



---

## 📸 Dashboard Preview

### Environment Summary
![Environment Summary](screenshots/SS_1.png)

### Recent Alerts
![Recent Alerts](screenshots/SS_2.png)

### Room-wise Monitoring
![Room Monitoring](screenshots/SS_3.png)

---

## ⚙️ How It Works

1. Sensors generate environmental data
2. Client sends data to API using POST requests
3. API:
   - stores data in database
   - evaluates alert conditions
4. Dashboard:
   - fetches data using GET requests
   - displays trends, alerts, and insights

---

## 📡 API Endpoints

### `POST /readings`
Send new sensor data

### `GET /readings`
Fetch latest sensor readings

### `GET /alerts`
Fetch generated alerts

---

## 📦 Example Sensor Payload

```json
{
  "device_id": "sensor_bedroom_01",
  "room": "bedroom",
  "temperature": 21.87,
  "humidity": 60.0,
  "motion": true,
  "air_quality": 45,
  "timestamp": "2026-03-17T12:00:00Z"
}
```


Tech Stack
1. Python
2. FastAPI
3. Streamlit
4. SQLite
5. Pandas
6. Requests

▶️ How to Run Locally
1. Install dependencies
pip install -r requirements.txt

2. Start API
uvicorn app.api.main:app --reload

3. Run sensor simulator
python -m app.simulator.sensor_simulator

4. Start dashboard
streamlit run app/dashboard/dashboard.py

```
Use Cases

1. Smart home monitoring
2. IoT system simulation
3. Environmental analytics
4. Anomaly detection systems
5. Learning full-stack data systems

```

```
Future Improvements
1. Machine learning anomaly detection
2. Time-based inactivity detection
3. MQTT-based communication
4. Cloud deployment (AWS/Azure)
5. Alert notifications (email/SMS)
6. User authentication
```
```
Why I Built This
This project was built to understand how real-time data systems work end-to-end — from data generation to intelligent visualization.
It reflects my interest in building scalable, intelligent systems combining data, APIs, and analytics.
```
```
Feedback
I am actively learning and open to feedback.
Feel free to reach out with suggestions or improvements!
```
