import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
import openai  # Correct import
from gtts import gTTS
import pygame
import os

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = ' '.join(c.lower().split()[1:])  # Handles multi-word song names
        link = musicLibrary.music.get(song, None)
        if link:
            webbrowser.open(link)
        else:
            pass # speak("Sorry, I couldn't find that song.")
    elif "news" in c.lower():
        try:
            r = requests.get(f"")
            if r.status_code == 200:
                data = r.json()
                articles = data.get('articles', [])
                for article in articles[:5]:  # Limit the number of news items
                    pass # speak(article['title'])
            else:
                pass # speak("Sorry, I couldn't fetch the news.")
        except Exception as e:
            print(f"News API error: {e}")
            # pass speak("Sorry, there was an error fetching the news.")
    else:
        pass # output = aiProcess(c)
        # speak(output)