# HomelabTempMonitor

A Python temperature and humidity monitor for a Raspberry Pi 3B+ using a DHT11 sensor. It was developed using Thonny.

## Hardware

- Raspberry Pi 3B+
- DHT11 temperature and humidity sensor
- Jumper wires
- Optional breadboard

## Wiring

Connect the DHT11 according to the pin arrangement of your sensor:

| DHT11 pin | Raspberry Pi |
|---|---|
| VCC | 3.3 V |
| Data | GPIO 4 |
| Ground | GND |

> Check the markings on your DHT11, as some modules include an extra pin or have reversed pin layouts.

## Installation

1. Update Raspberry Pi OS:

   ```bash
   sudo apt update
   sudo apt upgrade
   ```

2. Install Python dependencies:

   ```bash
   python3 -m pip install Adafruit_DHT
   ```

   If `pip` is unavailable:

   ```bash
   sudo apt install python3-pip
   python3 -m pip install Adafruit_DHT
   ```

3. Download or clone this repository:

   ```bash
   git clone https://github.com/theDinguslab/HomelabTempMonitor.git
   cd HomelabTempMonitor
   ```

## Usage

From the project directory, run:

```bash
python3 "homelabtempmon.py"
```

Press `Ctrl+C` to stop the program.

Alternatively, open the script in Thonny and press **Run**.

## Troubleshooting

- **Sensor is not detected:** Verify the power, ground, and GPIO connections.
- **Permission or module errors:** Make sure the script is running with Python 3 and dependencies are installed for that interpreter.
- **Unrealistic readings:** DHT11 readings can vary; place the sensor away from direct sunlight and heat sources.
- **GPIO 4 is unavailable:** Confirm that the GPIO pin in the script matches the pin selected in your wiring.
- **Library installation fails:** Review the error output and ensure Raspberry Pi OS and Python are fully updated.



This project is licensed under the [MIT License](LICENSE).
