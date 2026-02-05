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

# Load environment variables from .env file for API keys
load_dotenv()

# Initialize recognizer
recognizer = sr.Recognizer()

# Load API keys from environment variables
newsapi = os.getenv("NEWS_API_KEY")
openai.api_key = os.getenv("OPENAI_API_KEY")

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
            speak(f"Sorry, I don't know how to open {app_name}.")
    except Exception as e:
        speak(f"Failed to open {app_name}.")
        print(f"Error opening {app_name}: {e}")

def close_application(app_name):
    """Closes system applications based on user commands using psutil."""
    try:
        # Map the application name to its process name
        process_map = {
            "file explorer": "explorer.exe",
            "firefox": "firefox.exe",
            "fortnite": "FortniteClient-Win64-Shipping.exe",
            "control panel": "control.exe",
        }

        process_name = process_map.get(app_name.lower())
        if process_name:
            for proc in psutil.process_iter(['pid', 'name']):
                if proc.info['name'].lower() == process_name.lower():
                    proc.kill()
                    speak(f"{app_name} has been closed.")
                    return
            speak(f"{app_name} is not running.")
        else:
            speak(f"Sorry, I don't know how to close {app_name}.")
    except Exception as e:
        speak(f"Failed to close {app_name}.")
        print(f"Error closing {app_name}: {e}")

def ai_process(command):
    """Uses OpenAI's GPT to process commands."""
    try:
        completion = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a virtual assistant named Friday. Provide short responses."},
                {"role": "user", "content": command}
            ]
        )
        return completion.choices[0].message['content']
    except openai.error.AuthenticationError:
        speak("Sorry, there's an issue with the API key. Please check it.")
        return "Authentication error with OpenAI API."
    except openai.error.APIConnectionError:
        speak("Sorry, I couldn't connect to OpenAI. Please check your internet connection.")
        return "API connection error."
    except Exception as e:
        print(f"OpenAI API error: {e}")
        return "Sorry, I couldn't process that request."

def process_command(command):
    """Processes recognized commands and performs corresponding actions."""
    command = command.lower()
    
    if "open" in command:
        app_name = command.split("open ")[1]
        open_application(app_name)
    
    elif "close" in command:
        app_name = command.split("close ")[1]
        close_application(app_name)
    
    elif "play" in command:
        song = ' '.join(command.split()[1:])
        link = musicLibrary.music.get(song, None)
        if link:
            webbrowser.open(link)
        else:
            speak("Sorry, I couldn't find that song.")
    
    elif "news" in command:
        try:
            r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
            if r.status_code == 200:
                data = r.json()
                articles = data.get('articles', [])
                for article in articles[:5]:
                    speak(article['title'])
            else:
                speak("Sorry, I couldn't fetch the news.")
        except Exception as e:
            print(f"News API error: {e}")
            speak("Sorry, there was an error fetching the news.")
    
    else:
        output = ai_process(command)
        speak(output)

if __name__ == "__main__":
    speak("Initializing Friday....")
    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source)
                print("Listening for 'Friday'...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=2)
                word = recognizer.recognize_google(audio)
                if word.lower() == "friday":
                    speak("Yes?")
                    with sr.Microphone() as source:
                        print("Listening for command...")
                        audio = recognizer.listen(source)
                        command = recognizer.recognize_google(audio)
                        process_command(command)
        except sr.UnknownValueError:
            print("Sorry, I didn't catch that.")
        except Exception as e:
            print(f"Error: {e}")
