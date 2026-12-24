# Pico Simon

A simon memory game for the [Pi Pico](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html).

If you are not familiar with how to program the Pi Pico, checkout this tutorial:
https://projects.raspberrypi.org/en/projects/getting-started-with-the-pico/

Run the game in a simulator on Wokwi: https://wokwi.com/projects/449542051484130305

## How to Play
* Power on the board. The lights will flash and circle.
* Press to select the game:
  * red for reaction
    * an led will light
    * press the same color button as quick as you can
    * you start out with 1 second but it decreases with each correct press
    * if you timed out, all the lights will flash on/off multiple times
    * if you pressed the wrong key, the lights will twinkle by pairs
  * any other button for simon
    * three leds will light up in sequence
    * press the same color leds in the same order
    * the sequence will be repeated, slightly faster, with an additional led
    * continue entering each sequence as it gets longer and longer
    * when you get it wrong, the correct sequence will be displayed for you one more time
* After a game ends, the lights will start to circle and you can start a new game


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
