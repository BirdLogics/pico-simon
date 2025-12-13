# Pico Simon

A simon memory game for the [Pi Pico](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html).

If you are not familiar with how to program the Pi Pico, checkout this tutorial:
https://projects.raspberrypi.org/en/projects/getting-started-with-the-pico/

Run the game in a simulator on Wokwi: https://wokwi.com/projects/449542051484130305

## Breadboard Setup

![Breadboard and Wiring](/board-image.jpeg)

With the default configuration, the wiring should look like the below. You can
adjust which pins should be used at the top of main.py if needed, however.

### Button Pins

| Button            | Pin 1 | Pin 2  |
| ----------------- | ----- | ------ |
| Button 1 (Red)    | 16    | Ground |
| Button 2 (Green)  | 15    | Ground |
| Button 3 (Blue)   | 11    | Ground |
| Button 4 (Yellow) | 20    | Ground |

### LED Pins

The short side of each LED should connect to ground (-). The long side should
connect to a resistor. Connect the other side of the resistor to a GPIO pin.

| LED            | Cathode (short side) | Anode (long side) | Resistor |
| -------------- | -------------------- | ----------------- | -------- | 
| LED 1 (Red)    | Ground               | Resistor          | 18       |
| LED 2 (Green)  | Ground               | Resistor          | 13       |
| LED 3 (Blue)   | Ground               | Resistor          | 9        |
| LED 4 (Yellow) | Ground               | Resistor          | 22       |

