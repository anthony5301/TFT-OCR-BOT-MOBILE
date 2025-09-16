"""
Handles sending input to the game, coords contain a cartesian ordered pair (x, y)
"""

import random
from time import sleep
import pydirectinput
import screen_coords
pydirectinput.FAILSAFE = False


def left_click(coords: tuple) -> None:
    """Left clicks at argument ones coordinates"""
    offset: int = random.randint(-3, 3)
    pydirectinput.moveTo(coords[0] - offset, coords[1] - offset)
    pydirectinput.mouseDown()
    pydirectinput.mouseUp()
    print(f"left click {coords[0]}, {coords[1]}")


def swipe(coords: tuple, dest: tuple) -> None:
    """Right clicks at argument ones coordinates"""
    offset: int = random.randint(-3, 3)
    pydirectinput.moveTo(coords[0] - offset, coords[1] - offset)
    pydirectinput.mouseDown()
    sleep(0.1)
    pydirectinput.moveTo(dest[0] - offset, dest[1] - offset)
    sleep(0.1)
    pydirectinput.mouseUp()
    print(f"swipe {coords[0]}, {coords[1]}  to  {dest[0]}, {dest[1]}")


def sell(coords: tuple) -> None:
    """Presses e at argument ones coordinates"""
    x, y = screen_coords.SELLING_LOC.get_coords()
    offset: int = random.randint(-3, 3)
    pydirectinput.moveTo(coords[0] - offset, coords[1] - offset)
    pydirectinput.mouseDown()
    pydirectinput.moveTo(x - offset, y - offset)
    pydirectinput.mouseUp()
    print("sell")


def buy_xp() -> None:
    """Presses hotkey to purchase XP"""
    x, y = screen_coords.BUY_XP_LOC.get_coords()
    offset: int = random.randint(-3, 3)
    pydirectinput.moveTo(x - offset, y - offset)
    pydirectinput.mouseDown()
    pydirectinput.mouseUp()
    print("buyxp")


def reroll() -> None:
    """Presses hotkey to purchase reroll"""
    x, y = screen_coords.REROLL_POS.get_coords()
    offset: int = random.randint(-3, 3)
    pydirectinput.moveTo(x - offset, y - offset)
    pydirectinput.mouseDown()
    pydirectinput.mouseUp()
    print("reroll")


def press_esc() -> None:
    """Presses escape key"""
    pydirectinput.press("esc")

def press_f11() -> None:
    """Presses f11 key"""
    pydirectinput.press("f11")
