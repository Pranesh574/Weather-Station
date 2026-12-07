from machine import Pin, SoftI2C
import dht
import ssd1306
import time

# Initialize sensor, LED, and OLED
sensor = dht.DHT22(Pin(15))
led = Pin(2, Pin.OUT)
i2c = SoftI2C(scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

while True:
    sensor.measure()
    temp = sensor.temperature()
    hum = sensor.humidity()
    
    # Clear screen and draw updated telemetry
    oled.fill(0)
    oled.text("PRANESH.M // ESP", 0, 0)
    oled.text("----------------", 0, 10)
    oled.text(f"Temp: {temp:.1f} C", 0, 24)
    oled.text(f"Hum : {hum:.1f} %", 0, 38)
    
    if temp > 30:
        led.value(1)
        oled.text("STATUS: ALERT!", 0, 54)
    else:
        led.value(0)
        oled.text("STATUS: NORMAL", 0, 54)
        
    oled.show()
    time.sleep(2)
