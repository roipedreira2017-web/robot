from microbit import *

# LED Control for BBC micro:bit to control robot's lights

def turn_on_led():
    display.show(Image.YES)  # Display a check mark to indicate on
    # Add code to control the actual robot lights here

def turn_off_led():
    display.show(Image.NO)  # Display an X to indicate off
    # Add code to control the robot lights here

while True:
    if button_a.is_pressed():
        turn_on_led()
    elif button_b.is_pressed():
        turn_off_led()