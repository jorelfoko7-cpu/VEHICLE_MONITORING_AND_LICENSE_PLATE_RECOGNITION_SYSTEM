CREATE TABLE IF NOT EXISTS detections (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    plate_number TEXT NOT NULL,
    vehicle_type TEXT NOT NULL,
    detection_time TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_plate_number
ON detections(plate_number);