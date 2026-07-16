import time
import board
import adafruit_dht

dht_device = adafruit_dht.DHT11(board.D4, use_pulseio=False)

print("Starting Homelab Temp Monitoring... {click STOP to Exit}")

while True:
    try:
        temperature_c = dht_device.temperature
        humidity = dht_device.humidity
        
        temperature_f = temperature_c * 9 / 5 + 32
        
        print(f"Temp: {temperature_c}{chr(176)}C ({temperature_f:.1f}{chr(176)}F) | Humidity: {humidity}%")
        
    except RuntimeError as error:
        pass
    except Exception as e:
        dht_device.exit()
        raise e
    
    time.sleep(2.0)