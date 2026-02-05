import speech_recognition as sr
import webbrowser
import os
import subprocess
import requests
import openai
import musicLibrary
from dotenv import load_dotenv
from gtts import gTTS
import pygame
import psutil  # For managing system processes

import openai

open_subprocesses = {}

def open_application(app_name):
    """Opens system applications based on user commands."""
    try:
        if app_name == "file explorer":
            os.startfile("C:\\")  # Opens the C: directory
        elif app_name == "documents":
            os.startfile(os.path.join(os.environ["USERPROFILE"], "Documents"))  # Opens Documents folder
        elif app_name == "control panel":
            subprocess.Popen("control")  # Opens Control Panel
        elif app_name == "firefox":
            os.startfile("C:\\Program Files\\Mozilla Firefox\\firefox.exe")  # Opens Firefox
        elif app_name == "fortnite":
            os.startfile("C:\\Path\\to\\Fortnite\\FortniteGame\\Binaries\\Win64\\FortniteClient-Win64-Shipping.exe")  # Adjust path to Fortnite executable
        else:
            pass# speak(f"Sorry, I don't know how to open {app_name}.")
    except Exception as e:
        pass # speak(f"Failed to open {app_name}.")
        print(f"Error opening {app_name}: {e}")

def close_application(app_name):
    """Closes system applications based on user commands."""
    try:
        if app_name == "control panel":
            # If we opened the control panel as a subprocess, terminate it
            proc = open_subprocesses.get(app_name)
            if proc:
                proc.terminate()  # Terminate the subprocess
                # speak(f"{app_name} has been closed.")
                del open_subprocesses[app_name]  # Remove the reference
            else:
                pass # speak(f"{app_name} is not open.")
        else:
            # Use psutil to find and close standard applications
            process_map = {
                "file explorer": "explorer.exe",
                "firefox": "firefox.exe",
                "fortnite": "FortniteClient-Win64-Shipping.exe",
                "control panel": "control.exe"
            }

            process_name = process_map.get(app_name.lower())
            if process_name:
                for proc in psutil.process_iter(['pid', 'name']):
                    if proc.info['name'].lower() == process_name.lower():
                        proc.kill()
                        # speak(f"{app_name} has been closed.")
                        return
                # speak(f"{app_name} is not running.")
            else:
                pass # speak(f"Sorry, I don't know how to close {app_name}.")
    except Exception as e:
        # speak(f"Failed to close {app_name}.")
        print(f"Error closing {app_name}: {e}")

# open_application("control panel")
close_application("control panel")  