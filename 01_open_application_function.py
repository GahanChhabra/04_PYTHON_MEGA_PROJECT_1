import speech_recognition as sr
import os
import subprocess
import pygame
import psutil  # For managing system processes


def open_application(app_name):
    """Opens system applications based on user commands."""
    try:
        if app_name == "file explorer":
            os.startfile("C:\\")  # Opens the C: directory
        elif app_name == "folder documents":
            os.startfile(os.path.join(os.environ["USERPROFILE"], "Documents"))  # Opens Documents folder
        elif app_name == "documents":
            os.startfile("C:\\Users\\Gahan Chhabra\\OneDrive\\Documents")  # Opens Documents 
        elif app_name == "control panel":
            subprocess.Popen("control")  # Opens Control Panel
        elif app_name == "firefox":
            os.startfile("C:\\Program Files\\Mozilla Firefox\\firefox.exe")  # Opens Firefox
        elif app_name == "fortnite":
            os.startfile("C:\\Path\\to\\Fortnite\\FortniteGame\\Binaries\\Win64\\FortniteClient-Win64-Shipping.exe")  # Adjust path to Fortnite executable
        else:
            pass # speak(f"Sorry, I don't know how to open {app_name}.")
    except Exception as e:
        pass # speak(f"Failed to open {app_name}.")
        print(f"Error opening {app_name}: {e}")

open_application("control panel")