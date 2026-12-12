import adafruit_dht
import board
import time
import os
import sqlite3
from flask import Flask

conn = sqlite3.connect('DHTdata.db')
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS data (
        id INTEGER PRIMARY KEY,
        temperature TEXT,
        humidity TEXT
    )
""")

cursor.execute("""
    SELECT * FROM data
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

sensor = adafruit_dht.DHT11(board.D4)

app = Flask(__name__)

@app.route('/')
def hello_world():
    return '<p>Hello World</p>'

if __name__ == '__main__':
    app.run()

running = True
while running:
    try:
        temperature_c = sensor.temperature
        humidity = sensor.humidity

        cursor.execute("""
            INSERT INTO data (temperature, humidity) VALUES (?, ?)
        """,(f'{temperature_c:.1f}', f'{humidity:.1f}'))

        conn.commit()
        print(f"Temp={temperature_c:.1f}ºC, Humidity={humidity:.1f}%")
        time.sleep(2)

    except RuntimeError as error:
        print(error.args[0])
        time.sleep(2.0)
        continue

    except KeyboardInterrupt:
        print('Program stopped')
        running = False
        conn.close()

    except Exception as e:
        print('An unexpected error occurred:', str(e))
        running = False
        conn.close()
        sensor.exit()

conn.close()

