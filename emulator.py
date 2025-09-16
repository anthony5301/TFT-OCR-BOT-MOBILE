"""
Everything about adb, such as screen capture, click, swipe, open TFT
"""

# import os
import win32gui
from win32con import SW_RESTORE
from adb_shell.adb_device import AdbDeviceTcp
import mk_functions
import settings
# from adb_shell.auth.keygen import keygen
# from adb_shell.auth.sign_pythonrsa import PythonRSASigner

VM_IP_ADDRESS = "localhost"
PORT = 5555
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
DPI = "280"

def connect_to_emulator() -> AdbDeviceTcp:
    """Connect to emulator using adb."""
    for i in range(8):
        try:
            device = AdbDeviceTcp(
                VM_IP_ADDRESS, PORT + i * 2, default_transport_timeout_s=9.0
            )

            # adb_key_path = os.path.dirname(os.path.abspath(__file__)) + "/adbkey"
            # if not os.path.isfile(adb_key_path):
            #     keygen(adb_key_path)
            # with open(adb_key_path, encoding="utf-8") as f:
            #     priv = f.read()
            # with open(adb_key_path + '.pub', encoding="utf-8") as f:
            #     pub = f.read()
            # signer = PythonRSASigner(pub, priv)
            print(f"  Connecting to {VM_IP_ADDRESS}:{PORT + i * 2}")
            device.connect(rsa_keys=None, auth_timeout_s=0.1)
            return device
        except ConnectionRefusedError:
            continue
    raise ConnectionRefusedError("No emulator found.")

def setup_emulator_display(device: AdbDeviceTcp) -> None:
    """Change android resolution and dpi"""
    device.shell(f"wm size {SCREEN_WIDTH}x{SCREEN_HEIGHT}")
    device.shell(f"wm density {DPI}")

def check_tft(device: AdbDeviceTcp) -> bool:
    """Check TFT mobile is installed"""
    return bool(device.shell("pm list packages teamfighttactics"))

def start_tft(device: AdbDeviceTcp) -> None:
    """Start TFT mobile"""
    device.shell(f"am start -n {settings.PACKAGE_NAME}/{settings.ACTIVITY_NAME}")

def setup_screen(screen_x: int, screen_y: int) -> None:
    """Change emulator display resolution and size"""
    def callback(hwnd, extra):# pylint: disable=unused-argument
        """Function used to find the emulator window and set its size"""
        if settings.ANDROID_EMULATOR_NAME not in win32gui.GetWindowText(hwnd):
            return
        print(f"  Emulator window {win32gui.GetWindowText(hwnd)} found")
        win32gui.ShowWindow(hwnd, SW_RESTORE)
        win32gui.SetForegroundWindow(hwnd)# need fix
        mk_functions.press_f11()
        win32gui.MoveWindow(hwnd, 0, 0, screen_x, screen_y, True)
        rect = win32gui.GetWindowRect(hwnd)
        x_pos = rect[0]
        y_pos = rect[1]
        width = rect[2] - x_pos
        height = rect[3] - y_pos
        print(f"    Location: ({x_pos}, {y_pos})")
        print(f"    Size:     ({width}, {height})")
    win32gui.EnumWindows(callback, None)
