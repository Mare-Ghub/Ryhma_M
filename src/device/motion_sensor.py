
from gpiozero import MotionSensor
from datetime import datetime
import sqlite3
import time
import os

pir = MotionSensor(17)

# Tietokanta
DATABASE = "/home/pi/iot-project/database/measurements.db"


def save_motion(motion_detected):
    measured_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with sqlite3.connect(DATABASE) as conn:
            conn.execute("""
                INSERT INTO motion_events
                (measured_at, sensor, motion_detected)
                VALUES (?, ?, ?)
            """, (measured_at, "PIR", motion_detected))

        print(
            f"{'Motion detected' if motion_detected == 1 else 'No motion'}: {measured_at} -> {motion_detected}",
            flush=True
        )

    except sqlite3.Error as error:
        print(f"Database error: {error}", flush=True)


# Varmistetaan tietokannan kansion olemassaolo
os.makedirs(os.path.dirname(DATABASE), exist_ok=True)

# Luodaan taulu tarvittaessa
with sqlite3.connect(DATABASE) as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS motion_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            measured_at TEXT NOT NULL,
            sensor TEXT NOT NULL,
            motion_detected INTEGER NOT NULL
        )
    """)

print("Starting PIR sensor...", flush=True)
print("Checking motion every 2 seconds...", flush=True)

try:
    while True:
        # Tarkistetaan liiketunnistimen tila
        if pir.motion_detected:
            save_motion(1)
        else:
            save_motion(0)

        # Odotetaan 2 sekuntia ennen seuraavaa tarkistusta
        time.sleep(2)

except KeyboardInterrupt:
    print("\nProgram stopped", flush=True)

finally:
    pir.close()
