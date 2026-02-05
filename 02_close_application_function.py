import os
import subprocess
import pygame
import psutil  # For managing system processes


def close_application(app_name):
    """Closes system applications based on user commands using psutil."""
    try:
        # Map the application name to its process name
        process_map = {
            "file explorer": "explorer.exe",
            "firefox": "firefox.exe",
            "fortnite": "FortniteClient-Win64-Shipping.exe",
            "control panel": "control",
        }

        process_name = process_map.get(app_name.lower())
        if process_name:
            for proc in psutil.process_iter(['pid', 'name']):
                if proc.info['name'].lower() == process_name.lower():
                    proc.kill()
                    pass # speak(f"{app_name} has been closed.")
                    return
             # speak(f"{app_name} is not running.")
        else:
            pass# speak(f"Sorry, I don't know how to close {app_name}.")
    except Exception as e:
        # speak(f"Failed to close {app_name}.")
        print(f"Error closing {app_name}: {e}")