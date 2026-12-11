import glob
import time
import sqlite3
from datetime import datetime

DATABASE = "database/measurements.db"

devices = glob.glob("/sys/bus/w1/devices/28-*")

if not devices:
	print("Lämpötila-anturia ei löydy!")
	exit()

device_file = devices[0] + "/w1_slave"

def create_database():
	connection = sqlite3.connect(DATABASE)

	connection.execute("""
		CREATE TABLE IF NOT EXISTS measurements (
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			measured_at TEXT NOT NULL,
			sensor TEXT NOT NULL,
			temperature REAL NOT NULL
		)
	""")

	connection.commit()
	connection.close()



def read_temperature():
	with open(device_file, "r") as file:
		lines = file.readlines()

	if lines[0].strip().endswith("YES"):
		position = lines[1].find("t=")

		if position != -1:
			temperature = float(lines[1][position + 2:]) / 1000
			return temperature

	return None

def save_measurement(temperature):
	connection = sqlite3.connect(DATABASE)

	measured_at = datetime.now().astimezone().isoformat(
		timespec="seconds"
	)

	connection.execute(
		"""

		INSERT INTO measurements
		(measured_at, sensor, temperature)
		VALUES (?, ?, ?)
		""",
		(measured_at, "DS18B20", temperature)
	)

	connection.commit()
	connection.close()

create_database()

print("Lampotilamittausten tallennus kaynnissa.")
print("Lopeta painamalla ctrl+c")

try:
	while True:
		temperature = read_temperature()

		if temperature is not None:
			save_measurement(temperature)
			print(f"Tallennettu lampotila: {temperature:.2f} c")
		else:
			print("lampotilan lukeminen epaonnistui")

		time.sleep(2)

except KeyboardInterrupt:
	print("\nMittaus ja tallennus pysaytetty.")
