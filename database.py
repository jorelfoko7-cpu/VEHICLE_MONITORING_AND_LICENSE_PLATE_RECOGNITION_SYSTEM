import sqlite3
from datetime import datetime

DATABASE = "vehicles.db"


def connect_db():
    return sqlite3.connect(DATABASE)


def initialize_database():
    connection = connect_db()

    with open("database.sql", "r", encoding="utf-8") as file:
        connection.executescript(file.read())

    connection.commit()
    connection.close()


def save_detection(plate_number, vehicle_type="Unclassified"):
    connection = connect_db()
    cursor = connection.cursor()

    detection_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute(
        """
        INSERT INTO detections
        (plate_number, vehicle_type, detection_time)
        VALUES (?, ?, ?)
        """,
        (plate_number, vehicle_type, detection_time)
    )

    connection.commit()
    connection.close()


def get_recent_records(limit=20):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, plate_number, vehicle_type, detection_time
        FROM detections
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,)
    )

    records = cursor.fetchall()
    connection.close()

    return records


def search_plate(plate_number):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, plate_number, vehicle_type, detection_time
        FROM detections
        WHERE plate_number LIKE ?
        ORDER BY id DESC
        """,
        ("%" + plate_number + "%",)
    )

    records = cursor.fetchall()
    connection.close()

    return records


def get_statistics():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM detections")
    total = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(DISTINCT plate_number)
        FROM detections
        """
    )
    unique_plates = cursor.fetchone()[0]

    connection.close()

    return total, unique_plates