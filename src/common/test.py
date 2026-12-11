import sqlite3
import datetime

conn = sqlite3.connect("test.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS  measurements (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	sensor TEXT,
	value REAL,
	timestamp TEXT
)
""")

cursor.execute("""
INSERT INTO measurements (sensor, value, timestamp)
VALUES (?, ?, ?)
""", (
	"temperature",
	22.5,
	datetime.datetime.now().isoformat()
))


conn.commit()

cursor.execute("SELECT * FROM measurements")
for row in cursor.fetchall():
	print(row)

conn.close()
