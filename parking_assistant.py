# COSC 1351 | Group 3
# Team members: Myrlinski Jean-Charles, Favour Eziamaka, Christopher Garcia
# Project: Parking Spot Distance Helper
# Description: Raspberry Pi parking assistance using an ultrasonic sensor,
# a push-button reset, and green/yellow/red LED indicators.
# Note: Reconstructed from the supplied project-code screenshots.

import RPi.GPIO as GPIO
from time import sleep, monotonic

GPIO.setmode(GPIO.BCM)

# Pin assignments
RED = 18
YELLOW = 23
GREEN = 26
BUTTON = 20
TRIG = 13
ECHO = 12

# GPIO setup
GPIO.setup(RED, GPIO.OUT)
GPIO.setup(YELLOW, GPIO.OUT)
GPIO.setup(GREEN, GPIO.OUT)
GPIO.setup(BUTTON, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

GPIO.output(TRIG, GPIO.LOW)


# Turn off all LEDs
def turn_off_leds():
    GPIO.output(RED, GPIO.LOW)
    GPIO.output(YELLOW, GPIO.LOW)
    GPIO.output(GREEN, GPIO.LOW)


# Reset the parking system
def reset_system():
    print("Resetting system...")
    turn_off_leds()
    GPIO.output(TRIG, GPIO.LOW)
    sleep(1)

    # Turn on all LEDs to confirm reset
    GPIO.output(RED, GPIO.HIGH)
    GPIO.output(YELLOW, GPIO.HIGH)
    GPIO.output(GREEN, GPIO.HIGH)
    sleep(1)

    turn_off_leds()
    print("System ready!")


# Measure distance using ultrasonic sensor.
def get_distance():
    GPIO.output(TRIG, GPIO.LOW)
    sleep(0.000002)

    GPIO.output(TRIG, GPIO.HIGH)
    sleep(0.00001)
    GPIO.output(TRIG, GPIO.LOW)

    # Limit the wait for the rising edge of ECHO to 40 ms.
    timeout = monotonic() + 0.04

    while GPIO.input(ECHO) == GPIO.LOW:
        if monotonic() > timeout:
            return None

    start = monotonic()
    timeout = start + 0.04

    # Wait up to 40 ms for the falling edge of ECHO.
    while GPIO.input(ECHO) == GPIO.HIGH:
        if monotonic() > timeout:
            return None

    end = monotonic()

    # The echo makes a round trip. Use half the total sound travel distance.
    duration = end - start
    distance = duration * 34300 / 2

    return round(distance, 2)


# Show green at 25 cm or more, yellow from 18 cm, and steady red
# from 10 cm. Below 10 cm, flash red to signal a stop.
def parking_assist(distance):
    turn_off_leds()

    if distance >= 25:
        GPIO.output(GREEN, GPIO.HIGH)
        print("SAFE - Keep moving")

    elif distance >= 18:
        GPIO.output(YELLOW, GPIO.HIGH)
        print("CAUTION - Getting close")

    elif distance >= 10:
        GPIO.output(RED, GPIO.HIGH)
        print("WARNING - Too close")

    else:
        GPIO.output(RED, GPIO.HIGH)
        sleep(0.1)
        GPIO.output(RED, GPIO.LOW)
        print("STOP - Danger!")


# Main program
try:
    print("Group 3 Parking Assistance System")
    reset_system()

    while True:

        # Check if reset button is pressed
        if GPIO.input(BUTTON) == GPIO.LOW:
            reset_system()

            # Wait until button is released
            while GPIO.input(BUTTON) == GPIO.LOW:
                sleep(0.05)

        # Measure distance
        distance = get_distance()

        if distance is not None:
            print("Distance:", distance, "cm")
            parking_assist(distance)

            # Faster updates when extremely close
            if distance < 10:
                sleep(0.1)
            else:
                sleep(0.2)

        else:
            # Clear any old LED indication when the echo times out.
            turn_off_leds()
            print("Sensor error - No reading")
            sleep(0.2)

except KeyboardInterrupt:
    print("Parking system stopped.")

finally:
    turn_off_leds()
    GPIO.cleanup()
