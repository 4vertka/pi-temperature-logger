# DHT Temperature Logger

A Flask web app for Raspberry Pi that reads temperature and humidity from a DHT11 sensor, saves the readings to SQLite, and shows them as live charts and a table.

![Main](docs/dht_data_chart.png)
![DB](docs/dht_data_db.png)

## What's Done

- Reads the DHT11 sensor every 2 seconds in a background thread
- Start/stop capture from the web page
- Temperature and humidity charts on the main page
- Database page showing the latest 200 readings
- JSON API at `/api/data` with all readings
- Readings saved with timestamps in SQLite

## Hardware

- Raspberry Pi 4 Model B
- DHT11 sensor, data pin connected to GPIO 4

## Setup

```bash
python3 -m venv dht-env
source dht-env/bin/activate
pip install flask adafruit-circuitpython-dht
```

## Run

```bash
flask --app app run --host=0.0.0.0
```

Open `http://<raspberry-pi-ip>:5000` in a browser, then click **Start Capture**.
