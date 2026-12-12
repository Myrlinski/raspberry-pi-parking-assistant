# Raspberry Pi Parking Assistant

As a model car approaches the garage wall, a Raspberry Pi measures the gap with an ultrasonic sensor. Three LEDs guide the driver from green to yellow to red. Below 10 cm, the red LED flashes.

[Watch the demo on Google Drive](https://drive.google.com/file/d/1p_qikhy4JSLXPadWDY00hSl8gZjyET02/view?usp=sharing) · [Read the Python code](parking_assistant.py)

## Distance signals

| Distance to sensor | Signal | Driver action |
| --- | --- | --- |
| 25 cm or more | Green | Keep moving |
| 18 to under 25 cm | Yellow | Slow down |
| 10 to under 18 cm | Steady red | Prepare to stop |
| Under 10 cm | Flashing red | Stop |

The program sends a 10 µs trigger pulse and measures how long the echo stays high. It multiplies that time in seconds by 34,300 cm/s and divides by two because sound travels to the car and back. If either echo transition takes longer than 40 ms, the program clears the LEDs, prints a sensor error and retries.

## Run the model

Use a Raspberry Pi compatible with Python 3 and `RPi.GPIO`, an ultrasonic sensor, three LEDs with current-limiting resistors, a push button, a breadboard and jumper wires. This is a tabletop demonstration for a model car.

1. With power disconnected, wire the components using **BCM GPIO numbers**. Connect the button between GPIO 20 and ground. The program enables the internal pull-up resistor. Use a voltage divider or level shifter if the sensor outputs a 5 V echo to the Pi’s 3.3 V input.

   | Component | BCM GPIO |
   | --- | --- |
   | Green, yellow, red LEDs | 26, 23, 18 respectively |
   | Trigger, echo | 13, 12 respectively |
   | Reset button | 20 |

2. Start the Pi. With `RPi.GPIO` installed, run `python3 parking_assistant.py` from the project directory.
3. Watch for all three LEDs to light for one second at startup. Move the model toward the sensor and compare the terminal readings with the table.
4. Press and release the button to reset. Press **Ctrl+C** to exit and release the GPIO pins.

## Code walkthrough

### Configure the pins
![GPIO assignments and input and output setup](images/gpio_setup.png)

### Time the echo
![Trigger pulse and timeout checks for both echo transitions](images/distance_measurement.png)

### Select the LED
![Start of the distance threshold logic](images/parking_logic.png)

## Team

Houston Christian University · COSC 1351 · Group 3

Myrlinski Jean-Charles, Favour Eziamaka and Christopher Garcia

The Python file was reconstructed from project screenshots.
