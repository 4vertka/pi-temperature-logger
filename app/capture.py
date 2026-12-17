import threading
import adafruit_dht
import board
from .db import get_db

INTERVAL = 2 

_thread = None
_stop_event = threading.Event()


def _capture_loop(app):
    sensor = adafruit_dht.DHT11(board.D4)
    with app.app_context():
        db = get_db()
        while not _stop_event.is_set():
            try:
                temperature_c = sensor.temperature
                humidity = sensor.humidity

                db.execute(
                    'INSERT INTO dht_data (temperature, humidity) VALUES (?, ?)',
                    (round(temperature_c, 1), round(humidity, 1)),
                )
                db.commit()
                print(f"Temp={temperature_c:.1f}ºC, Humidity={humidity:.1f}%")
                _stop_event.wait(INTERVAL)

            except RuntimeError as error:
                # DHT11 often fails a read occasionally; just try again
                print(error.args[0])
                _stop_event.wait(INTERVAL)

            except Exception as e:
                print('An unexpected error occurred:', e)
                break

    sensor.exit()


def is_running():
    return (_thread is not None and _thread.is_alive()
            and not _stop_event.is_set())


def start_capture(app):
    global _thread
    if is_running():
        return
    _stop_event.clear()
    _thread = threading.Thread(target=_capture_loop, args=(app,), daemon=True)
    _thread.start()


def stop_capture():
    _stop_event.set()
