# 🌡️ ESP32 MicroPython Weather & Alert Station

A real-time temperature and humidity monitor built with **MicroPython** on the **ESP32**, featuring a live **SSD1306 OLED display** and an automated high-temperature LED alert.

## 🔗 Live Interactive Simulation
👉 **[Run this project live on Wokwi](https://wokwi.com/projects/482744093988484097)**

## ⚙️ Hardware & Wiring
* **Board:** ESP32 DevKit V1 (MicroPython)
* **Sensor:** DHT22 (`SDA` → `GPIO 15`, `VCC` → `3V3`, `GND` → `GND`)
* **Display:** 0.96" SSD1306 I2C OLED (`SCL` → `GPIO 22`, `SDA` → `GPIO 21`, `VCC` → `3V3`, `GND` → `GND`)
* **Alert Indicator:** Red LED + 220Ω Resistor (`GPIO 2` → `GND`)

## 📂 Files Included
* `main.py` — Main MicroPython script for reading sensor telemetry, updating the OLED screen, and triggering the temperature alert.
* `ssd1306.py` — MicroPython I2C driver for the SSD1306 OLED display.
* `diagram.json` — Wokwi circuit schematic and wiring configuration.

## 🚀 How It Works
1. Reads ambient temperature (°C) and relative humidity (%) every 2 seconds.
2. Displays live readings and system status on the 128×64 OLED screen.
3. Lights up the alert LED and switches the screen status to `ALERT!` whenever the temperature exceeds `30°C`.
