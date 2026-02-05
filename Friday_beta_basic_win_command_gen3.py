import pyautogui
import speech_recognition as sr

# Function to minimize all windows
def minimize_all_windows():
    pyautogui.hotkey("win", "d")

# Function to maximize the current window
def maximize_window():
    pyautogui.hotkey("win", "up")

# Function to minimize the current window
def minimize_window():
    pyautogui.hotkey("win", "down")

# Function to move the window to the left
def move_window_left():
    pyautogui.hotkey("win", "left")

# Function to move the window to the right
def move_window_right():
    pyautogui.hotkey("win", "right")

# Function to go back
def go_back():
    pyautogui.hotkey("alt", "left")

# Function to open task manager
def open_task_manager():
    pyautogui.hotkey("ctrl", "shift", "esc")

# Function to open the Start menu
def open_start_menu():
    pyautogui.press("win")

# Function to execute a command based on voice input
def execute_command(command):
    if "minimize all" in command:
        minimize_all_windows()
    elif "maximize" in command:
        maximize_window()
    elif "minimize" in command:
        minimize_window()
    elif "move left" in command:
        move_window_left()
    elif "move right" in command:
        move_window_right()
    elif "go back" in command:
        go_back()
    elif "task manager" in command:
        open_task_manager()
    elif "start menu" in command:
        open_start_menu()
    else:
        print("Command not recognized!")

# Main function to capture and process voice input
def main():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for a command...")
        try:
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio).lower()
            execute_command(command)
        except sr.UnknownValueError:
            print("Sorry, I didn't catch that.")
        except sr.RequestError:
            print("Could not request results. Check your internet connection.")

if __name__ == "__main__":
    while(True):
        main()
