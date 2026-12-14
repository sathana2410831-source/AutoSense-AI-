
import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "autosense.db"


# Initialise database
def init_db():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rpm REAL NOT NULL,
            oil_pressure REAL NOT NULL,
            fuel_pressure REAL NOT NULL,
            coolant_pressure REAL NOT NULL,
            oil_temp REAL NOT NULL,
            coolant_temp REAL NOT NULL,
            prediction INTEGER NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            faults TEXT
        )
    """)

    # Check existing database columns
    cursor.execute("PRAGMA table_info(predictions)")

    columns = [column[1] for column in cursor.fetchall()]

    # Add new column without deleting old records
    if "faults" not in columns:

        cursor.execute("""
            ALTER TABLE predictions
            ADD COLUMN faults TEXT
        """)

    conn.commit()
    conn.close()

    print("Database initialised successfully!")


# Save prediction and fault details
def save_prediction(values, prediction, faults):

    # Convert sensor values into Python floats
    values = [float(value) for value in values]

    # Convert prediction into Python integer
    prediction = int(prediction)

    # Convert fault sensor values into Python floats
    for fault in faults:
        fault["value"] = float(fault["value"])

    # Convert fault details into JSON
    fault_data = json.dumps(faults)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions (
            rpm,
            oil_pressure,
            fuel_pressure,
            coolant_pressure,
            oil_temp,
            coolant_temp,
            prediction,
            faults
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (*values, prediction, fault_data))

    conn.commit()
    conn.close()
# Retrieve prediction history
def get_predictions():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM predictions
        ORDER BY id DESC
    """)

    records = []

    for row in cursor.fetchall():

        record = dict(row)

        if record["faults"] is not None:
            record["faults"] = json.loads(record["faults"])

        records.append(record)

    conn.close()

    return records


if __name__ == "__main__":
    init_db()
    
# Retrieve a specific prediction by ID
def get_prediction_by_id(prediction_id):

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM predictions
        WHERE id = ?
    """, (prediction_id,))

    row = cursor.fetchone()

    conn.close()

    if row is None:
        return None

    record = dict(row)

    if record["faults"] is not None:
        record["faults"] = json.loads(record["faults"])

    return record
