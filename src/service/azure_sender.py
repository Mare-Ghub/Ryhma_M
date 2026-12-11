
from azure.iot.device import IoTHubDeviceClient, Message
import sqlite3
import json
import time

CONNECTION_STRING = "HostName=iot-project-rm.azure-devices.net;DeviceId=raspberry-pi-5;SharedAccessKey=3R0PCDXbuQGYBjOETAJUorOa4qUHTCs1hC5CEZg4yHs="

DATABASE_PATH = "/home/pi/iot-project/database/measurements.db"


def read_temperature():
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT temperature
            FROM measurements
            ORDER BY id DESC
            LIMIT 1
        """)

        result = cursor.fetchone()
        conn.close()

        return float(result[0]) if result else None

    except sqlite3.Error as error:
        print("Temperature database error:", error)
        return None


def read_motion():
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT motion_detected
            FROM motion_events
            ORDER BY id DESC
            LIMIT 1
        """)

        result = cursor.fetchone()
        conn.close()

        return int(result[0]) if result else 0

    except sqlite3.Error as error:
        print("Motion database error:", error)
        return 0


client = IoTHubDeviceClient.create_from_connection_string(
    CONNECTION_STRING
)

try:
    client.connect()
    print("Yhteys Azure IoT Hubiin muodostettu.")

    while True:

        temperature = read_temperature()
        motion = read_motion()

        data = {
            "device": "raspberry-pi-5",
            "temperature": temperature,
            "motion_detected": motion
        }

        message = Message(json.dumps(data))

        client.send_message(message)

        print("Lahetetty Azureen:", data)

        time.sleep(10)

except KeyboardInterrupt:
    print("Ohjelma pysaytetty.")

except Exception as error:
    print("Virhe:", error)

finally:
    client.shutdown()
