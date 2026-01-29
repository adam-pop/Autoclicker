import time 
import threading 
from pynput.mouse import Controller, Button
from pynput.keyboard import Listener, KeyCode, Key

TOGGLE_KEY = KeyCode(char="s")
clicking = False
mouse = Controller()

def clicker():
    while True:
        if clicking:
            mouse.click(Button.left, 1)
        # time.sleep(0.001) # clicks for 1000 per second
        time.sleep(0.0001) # clicks for 10k per second
        # time.sleep(0.01) # clicks for 100 clicks per second
        # time.sleep(1) # clicks for 1 clicks per second

def toggle_event(key):
    global clicking
    if key == Key.esc:
        clicking = False
        return False  # Stops the listener and exits
    
    if key == TOGGLE_KEY:
        clicking = not clicking
click_thread = threading.Thread(target=clicker, daemon =True)
click_thread.start()

with Listener(on_press=toggle_event) as listener:
    listener.join()