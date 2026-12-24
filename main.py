"""
A simon memory game for the Pi Pico.

The user pushes buttons in a specific order shown
by the LEDs.
"""

import random
import time
from machine import Pin

# The pin numbers can be adjusted as needed
BUTTONS = [
    Pin(16, Pin.IN, Pin.PULL_UP),  # Red
    Pin(15, Pin.IN, Pin.PULL_UP),  # Green
    Pin(11, Pin.IN, Pin.PULL_UP),  # Blue
    Pin(20, Pin.IN, Pin.PULL_UP),  # Yellow
]

# The number of leds/buttons can also be adjusted
LEDS = [
    Pin(18, Pin.OUT),  # Red
    Pin(13, Pin.OUT),  # Green
    Pin(9, Pin.OUT),   # Blue
    Pin(22, Pin.OUT),  # Yellow
]

POWER_LED = Pin(25, Pin.OUT)

INITIAL_SPEED_MS = 1000
MIN_SPEED_MS = 175
SPEED_CHANGE_RATE = 60

time.sleep_ms(100)  # Wait for USB to become ready


def wait_for_button(buttons: list[Pin], timeout_ms=None) -> int | None:
    """
    Waits for any of the buttons in the list to be pressed. Returns the
    index of the button pressed in the list if one is pressed.

    If `timeout_ms` is provided, will return None after the
    timeout is over.
    """

    timer = time.ticks_ms()

    while True:
        for i, button in enumerate(buttons):
            if not button.value():
                print("Button", i, "pressed")
                return i

        if (
            timeout_ms is not None
            and time.ticks_diff(time.ticks_ms(), timer) > timeout_ms
        ):
            return None

        machine.idle()


def wait_for_release(button: Pin, debounce_ms: int = 20):
    """
    Waits for the button to be released. The button release will be
    debounced.
    """
    timer = time.ticks_ms()

    while time.ticks_diff(time.ticks_ms(), timer) < debounce_ms:
        if not button.value():
            timer = time.ticks_ms()

    machine.idle()


def set_leds(leds: list[Pin], value: bool):
    """
    Turns off all leds in the list.
    """
    for led in leds:
        led.value(value)


def power_off():
    """
    Goes into deep sleep. The power must be cycled to wake up.
    The battery is still used a bit in deep sleep, so leave
    light on to make sure it is turned off later.
    """
    POWER_LED.on()
    machine.deepsleep()


class GameState:
    """
    A list of different states the game can be in.
    """

    Start = 1
    Game = 2
    Game2 = 3


class Game:
    """
    Handles the game logic.
    """

    sequence: list[int]

    state: GameState

    def __init__(self):
        self.sequence = []
        self.state = GameState.Start

    def main_loop(self):
        """
        This main loop runs forever and figures out what needs to run
        depending on the game state.
        """
        while True:
            if self.state == GameState.Start:
                self.start_state()
            elif self.state == GameState.Game:
                self.game_state()
            elif self.state == GameState.Game2:
                self.game2_run()
            else:
                raise NotImplementedError()

    def start_state(self):
        """
        Handles the start state. This state basically waits for a
        button to be pressed, then starts the game.
        """

        led = 0

        sleep_counter = 0

        LEDS[led].on()

        button = None
        while button is None:
            button = wait_for_button(BUTTONS, timeout_ms=200)
            LEDS[led].off()

            led += 1
            if led >= len(LEDS):
                led = 0

            # Save the battery after 10 minutes
            sleep_counter += 1
            if sleep_counter > 3000:
                power_off()

            LEDS[led].on()

        LEDS[led].off()

        wait_for_release(BUTTONS[button])
        time.sleep_ms(1000)

        if button == 0:
            self.game2_run()
        else:
            self.start_game()

    def start_game(self):
        """
        Picks the first random sequence, and initializes the
        game state.
        """

        print("Start game")

        random.seed(time.ticks_cpu())

        self.sequence = [random.randint(0, len(LEDS) - 1) for _ in range(3)]
        self.state = GameState.Game

    def game_state(self):
        """
        Handles the game state. This state displays the pattern,
        recieves the pattern from the user, and ends or continues
        the game.
        """

        self.display_sequence()

        if self.read_sequence():
            self.sequence.append(random.randint(0, len(LEDS) - 1))
            time.sleep_ms(100)
        else:
            self.game_end()

    def game2_run(self):
        """
        Run the 2nd Game.
        """
        delay_ms = 1000
        while True:
            led = random.randint(0,len(LEDS)-1)
            LEDS[led].on()
            button = wait_for_button(BUTTONS, delay_ms)
            LEDS[led].off()
            if button is None:
                self.game2_timeout()
                break
            wait_for_release(BUTTONS[button])
            if led != button:
                self.game2_wrong()
                break
            time.sleep_ms(10)
            delay_ms = delay_ms - 25

    def game2_timeout(self):
        for _ in range(5):
            set_leds(LEDS, 0)
            time.sleep_ms(100)
            set_leds(LEDS, 1)
            time.sleep_ms(100)
        set_leds(LEDS, 0)
        self.state = GameState.Start

    def game2_wrong(self):
        for _ in range(3):
            LEDS[0].on();
            LEDS[1].off();
            LEDS[2].on();
            LEDS[3].off();
            time.sleep_ms(250)
            LEDS[0].off();
            LEDS[1].on();
            LEDS[2].off();
            LEDS[3].on();
            time.sleep_ms(250)
        set_leds(LEDS, 0)
        self.state = GameState.Start

    def display_sequence(self, min_speed_ms: int = MIN_SPEED_MS):
        """
        Displays the sequence with increasing speed.
        """

        speed = max(
            min_speed_ms, INITIAL_SPEED_MS - len(self.sequence) * SPEED_CHANGE_RATE
        )
        ms_on = speed // 2
        ms_off = speed // 2 + speed // 4

        for led in self.sequence:
            time.sleep_ms(ms_off)
            LEDS[led].on()
            time.sleep_ms(ms_on)

            LEDS[led].off()

    def read_sequence(self, flash_ms: int = 500, timeout_ms: int = 9_500) -> bool:
        """
        Receives the sequence from the user. Returns true
        if the user correctly enters the sequence.

        The user has flash_ms + timeout_ms time to enter the
        button or false will be returned.
        """

        button = wait_for_button(BUTTONS, flash_ms)

        for correct_button in self.sequence:
            if button is None:
                button = wait_for_button(BUTTONS, timeout_ms)

            if button != correct_button:
                return False

            LEDS[correct_button].on()
            wait_for_release(BUTTONS[correct_button])

            button = wait_for_button(BUTTONS, flash_ms)
            LEDS[correct_button].off()

        return True

    def game_end(self):
        """
        Ends the game.
        """

        print("Game end")
        print("Score:", len(self.sequence))

        set_leds(LEDS, 1)
        time.sleep_ms(1500)
        set_leds(LEDS, 0)
        time.sleep_ms(1000)

        self.display_sequence(500)
        time.sleep_ms(1000)

        for _ in range(3):
            set_leds(LEDS, 0)
            time.sleep_ms(250)
            set_leds(LEDS, 1)
            time.sleep_ms(250)
        set_leds(LEDS, 0)
        time.sleep_ms(500)

        self.state = GameState.Start


if __name__ == "__main__":
    game = Game()
    game.main_loop()
