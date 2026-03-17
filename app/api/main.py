# from fastapi import FastAPI
# from pydantic import BaseModel
# from app.db.database import init_db, get_connection

# app = FastAPI(title="Ambient Intelligence Hub API")

# class SensorReading(BaseModel):
#     device_id: str
#     room: str
#     temperature: float
#     humidity: float
#     light: float
#     motion: bool
#     air_quality: float
#     timestamp: str

# @app.on_event("startup")
# def startup_event():
#     init_db()

# @app.get("/")
# def root():
#     return {"message": "Ambient Intelligence Hub API is running"}

# @app.post("/readings")
# def create_reading(reading: SensorReading):
#     with get_connection() as conn:
#         conn.execute(
#             """
#             INSERT INTO readings (
#                 device_id, room, temperature, humidity, light, motion, air_quality, timestamp
#             ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
#             """,
#             (
#                 reading.device_id,
#                 reading.room,
#                 reading.temperature,
#                 reading.humidity,
#                 reading.light,
#                 int(reading.motion),
#                 reading.air_quality,
#                 reading.timestamp,
#             ),
#         )
#         conn.commit()
#     return {"status": "success", "reading_saved": True}

# @app.get("/readings")
# def get_readings():
#     with get_connection() as conn:
#         rows = conn.execute(
#             "SELECT * FROM readings ORDER BY id DESC LIMIT 100"
#         ).fetchall()
#     return [dict(row) for row in rows]




## Day 3 Update #########



# from fastapi import FastAPI
# from pydantic import BaseModel
# from app.db.database import init_db, get_connection
# from app.services.alert_engine import detect_alerts
# from datetime import datetime, UTC

# app = FastAPI(title="Ambient Intelligence Hub API")


# class SensorReading(BaseModel):
#     device_id: str
#     room: str
#     temperature: float
#     humidity: float
#     light: float
#     motion: bool
#     air_quality: float
#     timestamp: str


# @app.on_event("startup")
# def startup_event():
#     init_db()


# @app.get("/")
# def root():
#     return {"message": "Ambient Intelligence Hub API is running"}


# @app.post("/readings")
# def create_reading(reading: SensorReading):
#     reading_dict = reading.dict()

#     # Save sensor reading
#     with get_connection() as conn:
#         conn.execute(
#             """
#             INSERT INTO readings (
#                 device_id, room, temperature, humidity, light, motion, air_quality, timestamp
#             ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
#             """,
#             (
#                 reading.device_id,
#                 reading.room,
#                 reading.temperature,
#                 reading.humidity,
#                 reading.light,
#                 int(reading.motion),
#                 reading.air_quality,
#                 reading.timestamp,
#             ),
#         )

#         # Detect and save alerts
#         alerts = detect_alerts(reading_dict)

#         for alert in alerts:
#             conn.execute(
#                 """
#                 INSERT INTO alerts (
#                     device_id, room, alert_type, alert_message, created_at
#                 ) VALUES (?, ?, ?, ?, ?)
#                 """,
#                 (
#                     alert["device_id"],
#                     alert["room"],
#                     alert["alert_type"],
#                     alert["alert_message"],
#                     datetime.now(UTC).isoformat(),
#                 ),
#             )

#         conn.commit()

#     return {
#         "status": "success",
#         "reading_saved": True,
#         "alerts_generated": len(alerts)
#     }


# @app.get("/readings")
# def get_readings():
#     with get_connection() as conn:
#         rows = conn.execute(
#             """
#             SELECT * FROM readings
#             ORDER BY id DESC
#             LIMIT 100
#             """
#         ).fetchall()

#     return [dict(row) for row in rows]


# @app.get("/alerts")
# def get_alerts():
#     with get_connection() as conn:
#         rows = conn.execute(
#             """
#             SELECT * FROM alerts
#             ORDER BY id DESC
#             LIMIT 50
#             """
#         ).fetchall()

#     return [dict(row) for row in rows]



### Day 4 Update ####

from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, UTC

from app.db.database import init_db, get_connection
from app.services.alert_engine import detect_alerts

app = FastAPI(title="Ambient Intelligence Hub API")


class SensorReading(BaseModel):
    device_id: str
    room: str
    temperature: float
    humidity: float
    light: float
    motion: bool
    air_quality: float
    timestamp: str


@app.on_event("startup")
def startup_event():
    init_db()


@app.get("/")
def root():
    return {"message": "Ambient Intelligence Hub API is running"}


@app.post("/readings")
def create_reading(reading: SensorReading):
    reading_dict = reading.model_dump()

    with get_connection() as conn:
        # Save the sensor reading first
        conn.execute(
            """
            INSERT INTO readings (
                device_id, room, temperature, humidity, light, motion, air_quality, timestamp
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                reading.device_id,
                reading.room,
                reading.temperature,
                reading.humidity,
                reading.light,
                int(reading.motion),
                reading.air_quality,
                reading.timestamp,
            ),
        )

        # Generate alerts based on the reading
        alerts = detect_alerts(reading_dict)

        # Save any generated alerts
        for alert in alerts:
            conn.execute(
                """
                INSERT INTO alerts (
                    device_id, room, alert_type, alert_message, severity, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    alert["device_id"],
                    alert["room"],
                    alert["alert_type"],
                    alert["alert_message"],
                    alert["severity"],
                    datetime.now(UTC).isoformat(),
                ),
            )

        conn.commit()

    return {
        "status": "success",
        "reading_saved": True,
        "alerts_generated": len(alerts)
    }


@app.get("/readings")
def get_readings():
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT * FROM readings
            ORDER BY id DESC
            LIMIT 200
            """
        ).fetchall()

    return [dict(row) for row in rows]


@app.get("/alerts")
def get_alerts():
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT * FROM alerts
            ORDER BY id DESC
            LIMIT 100
            """
        ).fetchall()

    return [dict(row) for row in rows]
