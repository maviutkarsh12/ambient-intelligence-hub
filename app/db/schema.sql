
-- CREATE TABLE IF NOT EXISTS readings (
--     id INTEGER PRIMARY KEY AUTOINCREMENT,
--     device_id TEXT NOT NULL,
--     room TEXT NOT NULL,
--     temperature REAL NOT NULL,
--     humidity REAL NOT NULL,
--     light REAL NOT NULL,
--     motion INTEGER NOT NULL,
--     air_quality REAL NOT NULL,
--     timestamp TEXT NOT NULL
-- );

-- CREATE TABLE IF NOT EXISTS alerts (
--     id INTEGER PRIMARY KEY AUTOINCREMENT,
--     device_id TEXT NOT NULL,
--     room TEXT NOT NULL,
--     alert_type TEXT NOT NULL,
--     alert_message TEXT NOT NULL,
--     created_at TEXT NOT NULL
-- );

-- Day 4 --

CREATE TABLE IF NOT EXISTS readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    room TEXT NOT NULL,
    temperature REAL NOT NULL,
    humidity REAL NOT NULL,
    light REAL NOT NULL,
    motion INTEGER NOT NULL,
    air_quality REAL NOT NULL,
    timestamp TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    room TEXT NOT NULL,
    alert_type TEXT NOT NULL,
    alert_message TEXT NOT NULL,
    severity TEXT NOT NULL,
    created_at TEXT NOT NULL
);
