"""
Where the bot execution starts & contains the game loop that keeps the bot running indefinitely
"""
import ctypes
import sys
import multiprocessing
from ui import UI
import emulator
import auto_queue
from game import Game
from vec4 import Vec4
from vec2 import Vec2


def game_loop(ui_queue: multiprocessing.Queue, screen_x: int, screen_y: int) -> None:
    """Keeps the program running indefinetly by calling queue and game start in a loop"""
    while True:
        Vec4.setup_screen(0, 0, screen_x, screen_y)
        Vec2.setup_screen(0, 0, screen_x, screen_y)
        auto_queue.queue()
        Game(ui_queue)

def is_admin():
    """Check if bot is running as admin to prevent bot can't move in-game"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except: # pylint: disable=bare-except
        return False

if __name__ == "__main__":
    # if settings.LEAGUE_CLIENT_PATH is None:
    #     raise ValueError("No league client path specified. Please set the path in settings.py")
    if is_admin():
        message_queue = multiprocessing.Queue()
        overlay: UI = UI(message_queue)
        user32 = ctypes.windll.user32
        screensize_x, screensize_y = user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)
        game_thread = multiprocessing.Process(target=game_loop, args=(message_queue, screensize_x, screensize_y))

        print("TFT OCR | https://github.com/jfd02/TFT-OCR-BOT")
        print("Close this window to terminate the overlay window & program")
        print("\n\n[Android Emulator Setup]")
        adbdevice = emulator.connect_to_emulator()
        if adbdevice.available:
            print("  Emulator device connected")
            print("  Setting up screen")
            emulator.setup_emulator_display(adbdevice)
            emulator.setup_screen(screensize_x, screensize_y)
            print("  Checking TFT")
            if not emulator.check_tft(adbdevice):
                raise FileNotFoundError("No TFT mobile installed")
            print("  Found TFT mobile, opening it")
            emulator.start_tft(adbdevice)
            game_thread.start()
            overlay.ui_loop()
        else:
            print("  Emulator device not available")
    else:
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
