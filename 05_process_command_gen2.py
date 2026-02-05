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
import psutil 

from selfmodule import open_application 
from selfmodule import close_application
from selfmodule import speak

newsapi = os.getenv("NEWS_API_KEY")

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
    
    elif "search" in command:
        # Extract the search query
        search_query = command.split("search ", 1)[1]
        speak(f"Searching for {search_query} on Google.")
        # Open the Google search in the default web browser
        webbrowser.open(f"https://www.google.com/search?q={search_query}")
    
    else:
        pass # output = ai_process(command)
        # speak(output)