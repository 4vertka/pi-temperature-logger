import adafruit_dht
import board
import time
import os

sensor = adafruit_dht.DHT11(board.D4)

running = True

while running:
    try:
        temperature_c = sensor.temperature
        humidity = sensor.humidity

        print(f"Temp={temperature_c:.1f}ºC, Humidity={humidity:.1f}%")

        time.sleep(2)

    except RuntimeError as error:
        print(error.args[0])
        time.sleep(2.0)
        continue

    except KeyboardInterrupt:
        print('Program stopped')
        running = False
        file.close()

    except Exception as e:
        print('An unexpected error occurred:', str(e))
        running = False
        file.close()
        sensor.exit()
