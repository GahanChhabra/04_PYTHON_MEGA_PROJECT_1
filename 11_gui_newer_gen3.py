import tkinter as tk
from tkinter import messagebox
import threading
import time
import os
import signal
from Friday_main_gen2 import speak, process_command  # Assuming your original script is `main_script.py`
import speech_recognition as sr

# Global variables
listening = False
terminate_flag = False
recognizer = sr.Recognizer()

# Function to update listening animation
def listening_animation(label):
    while listening:
        for text in ["Listening.", "Listening..", "Listening..."]:
            if not listening:
                break
            label.config(text=text)
            time.sleep(0.5)

# Function to start listening for a command
def start_listening(status_label):
    global listening, terminate_flag
    terminate_flag = False
    listening = True

    # Update the GUI to show listening animation
    threading.Thread(target=listening_animation, args=(status_label,), daemon=True).start()

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            speak("I'm listening.")
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)
            command = recognizer.recognize_google(audio)
            listening = False  # Stop animation
            process_command(command)  # Process the command
    except sr.UnknownValueError:
        listening = False
        messagebox.showinfo("Info", "Sorry, I didn't catch that.")
    except Exception as e:
        listening = False
        messagebox.showerror("Error", f"Error: {e}")

# Function to stop listening immediately
def stop_listening():
    global listening
    if listening:
        listening = False
        speak("Listening stopped.")
        messagebox.showinfo("Info", "Listening stopped.")
    else:
        messagebox.showinfo("Info", "Nothing to stop. Assistant is idle.")

# Function to terminate current action
def terminate_action():
    global listening, terminate_flag
    listening = False
    terminate_flag = True
    speak("Action terminated.")
    messagebox.showinfo("Info", "Current action terminated.")

# Main GUI function
def create_gui():
    root = tk.Tk()
    root.title("Friday Assistant")

    # Status label to show listening animation
    status_label = tk.Label(root, text="Idle", font=("Arial", 14))
    status_label.pack(pady=20)

    # Button to start listening
    listen_button = tk.Button(root, text="Start Listening (Ctrl+L)", command=lambda: threading.Thread(target=start_listening, args=(status_label,), daemon=True).start())
    listen_button.pack(pady=10)

    # Button to stop listening
    stop_button = tk.Button(root, text="Stop Listening (Ctrl+S)", command=stop_listening)
    stop_button.pack(pady=10)

    # Button to terminate actions
    terminate_button = tk.Button(root, text="Terminate Action (Ctrl+T)", command=terminate_action)
    terminate_button.pack(pady=10)

    # Exit button
    exit_button = tk.Button(root, text="Exit (Ctrl+E)", command=root.quit)
    exit_button.pack(pady=10)

    # Shortcut key bindings
    root.bind("<Control-l>", lambda event: threading.Thread(target=start_listening, args=(status_label,), daemon=True).start())
    root.bind("<Control-s>", lambda event: stop_listening())
    root.bind("<Control-t>", lambda event: terminate_action())
    root.bind("<Control-e>", lambda event: root.quit())

    # Start the GUI event loop
    root.mainloop()

if __name__ == "__main__":
    create_gui()
