import time
import threading
import sys 
from pynput.keyboard import Listener, KeyCode, Key, Controller

# === CONFIGURATION ===
TOGGLE_KEY = KeyCode(char="s")  # Press 's' to start/stop

# ===CLI argument handling===
if len(sys.argv) < 2:
    print("Usage: python main2.py <key>")
    sys.exit(1)

target_arg = sys.argv[1]

# If single char
if len(target_arg): TARGET_KEY = target_arg	

# If special keys
elif hasattr(Key, target_arg): TARGET_KEY = getattr(Key, target_arg)

else: 
    print(f"Invalid key: {target_arg}")
    sys.exit(1)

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
        time.sleep(0.001)  # 1000 presses per second
        # time.sleep(0.0001) # 10k presses per second
        # time.sleep(0.01)   # 100 presses per second
        # time.sleep(1)        # 1 press per second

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
