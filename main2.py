import time
import threading
from pynput.keyboard import Listener, KeyCode, Key, Controller

# === CONFIGURATION ===
TOGGLE_KEY = KeyCode(char="s")  # Press 's' to start/stop
TARGET_KEY = "z"                 # The key to auto-press (change to "3" for number 3)

# === STATE ===
pressing = False
keyboard = Controller()

def key_presser():
    while True:
        if pressing:
            keyboard.press(TARGET_KEY)
            keyboard.release(TARGET_KEY)
            time.sleep(3)
        # Speed configurations (same as mouse autoclicker):
        # time.sleep(0.001)  # 1000 presses per second
        # time.sleep(0.0001) # 10k presses per second
        # time.sleep(0.01)   # 100 presses per second
        time.sleep(1)        # 1 press per second

def toggle_event(key):
    global pressing
    if key == Key.esc:
        pressing = False
        return False  # Stops the listener and exits

    if key == TOGGLE_KEY:
        pressing = not pressing

press_thread = threading.Thread(target=key_presser, daemon=True)
press_thread.start()

with Listener(on_press=toggle_event) as listener:
    listener.join()
