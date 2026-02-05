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

# xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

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
        # speak("Sorry, there's an issue with the API key. Please check it.")
        return "Authentication error with OpenAI API."
    except openai.error.APIConnectionError:
        # speak("Sorry, I couldn't connect to OpenAI. Please check your internet connection.")
        return "API connection error."
    except Exception as e:
        print(f"OpenAI API error: {e}")
        return "Sorry, I couldn't process that request."