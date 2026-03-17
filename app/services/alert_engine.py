# def detect_alerts(reading: dict) -> list[dict]:
#     alerts = []

#     if reading["temperature"] > 28:
#         alerts.append({
#             "device_id": reading["device_id"],
#             "room": reading["room"],
#             "alert_type": "HIGH_TEMPERATURE",
#             "alert_message": f"High temperature detected in {reading['room']}"
#         })

#     if reading["humidity"] > 60:
#         alerts.append({
#             "device_id": reading["device_id"],
#             "room": reading["room"],
#             "alert_type": "HIGH_HUMIDITY",
#             "alert_message": f"High humidity detected in {reading['room']}"
#         })

#     if reading["air_quality"] > 70:
#         alerts.append({
#             "device_id": reading["device_id"],
#             "room": reading["room"],
#             "alert_type": "POOR_AIR_QUALITY",
#             "alert_message": f"Poor air quality detected in {reading['room']}"
#         })

#     return alerts

### Day 4 ###
# def detect_alerts(reading: dict) -> list[dict]:
#     alerts = []

#     if reading["temperature"] > 28:
#         alerts.append({
#             "device_id": reading["device_id"],
#             "room": reading["room"],
#             "alert_type": "HIGH_TEMPERATURE",
#             "alert_message": f"High temperature detected in {reading['room']}",
#             "severity": "warning"
#         })

#     if reading["humidity"] > 60:
#         alerts.append({
#             "device_id": reading["device_id"],
#             "room": reading["room"],
#             "alert_type": "HIGH_HUMIDITY",
#             "alert_message": f"High humidity detected in {reading['room']}",
#             "severity": "warning"
#         })

#     if reading["air_quality"] > 70:
#         alerts.append({
#             "device_id": reading["device_id"],
#             "room": reading["room"],
#             "alert_type": "POOR_AIR_QUALITY",
#             "alert_message": f"Poor air quality detected in {reading['room']}",
#             "severity": "critical"
#         })

#     return alerts


### Day 5 ###

def detect_alerts(reading: dict) -> list[dict]:
    alerts = []

    if reading["temperature"] > 28:
        alerts.append({
            "device_id": reading["device_id"],
            "room": reading["room"],
            "alert_type": "HIGH_TEMPERATURE",
            "alert_message": f"High temperature detected in {reading['room']}",
            "severity": "warning"
        })

    if reading["humidity"] > 60:
        alerts.append({
            "device_id": reading["device_id"],
            "room": reading["room"],
            "alert_type": "HIGH_HUMIDITY",
            "alert_message": f"High humidity detected in {reading['room']}",
            "severity": "warning"
        })

    if reading["air_quality"] > 70:
        alerts.append({
            "device_id": reading["device_id"],
            "room": reading["room"],
            "alert_type": "POOR_AIR_QUALITY",
            "alert_message": f"Poor air quality detected in {reading['room']}",
            "severity": "critical"
        })

    # Demo-mode inactivity alert:
    # If no motion in a reading, raise a light warning.
    # In a real system we would check inactivity over time.
    if reading["motion"] is False:
        alerts.append({
            "device_id": reading["device_id"],
            "room": reading["room"],
            "alert_type": "NO_MOTION_DETECTED",
            "alert_message": f"No motion currently detected in {reading['room']}",
            "severity": "warning"
        })

    return alerts
