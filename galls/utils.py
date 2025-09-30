# utils.py
import pyautogui
import os
import time  # Add this import
from dotenv import load_dotenv

load_dotenv()

CONSOLE_FILE = os.getenv('CONSOLE_FILE')
EXEC_FILE = os.getenv('EXEC_FILE')

def write_command(command):
    with open(EXEC_FILE, 'w', encoding='utf-8') as f:
        f.write(command)

def press_key():
    time.sleep(0.2)
    pyautogui.press('l')

def press_key_no_delay():
    pyautogui.press('l')