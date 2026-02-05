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

        import speech_recognition as sr


def close_application(app_name):
    """Closes system applications based on user commands using psutil."""
    try:
        # Map the application name to its process name
        process_map = {
            "file explorer": "explorer.exe",
            "firefox": "firefox.exe",
            "fortnite": "FortniteClient-Win64-Shipping.exe",
            "control panel": "control",
            "documents":"C:\\Users\\Gahan Chhabra\\OneDrive\\Documents"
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

def speak(text):
    """Uses gTTS to convert text to speech, saving it as an mp3 and playing it."""
    try:
        tts = gTTS(text, lang='en')
        tts.save("temp.mp3")

        # Initialize Pygame mixer
        pygame.mixer.init()

        # Load the MP3 file
        pygame.mixer.music.load('temp.mp3')

        # Play the MP3 file
        pygame.mixer.music.play()

        # Keep the program running until the audio finishes
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        # Cleanup the temp file
        pygame.mixer.music.unload()
        os.remove("temp.mp3")
    except Exception as e:
        print(f"Error in TTS: {e}")