import tkinter as tk
from tkinter import messagebox
import threading
from Friday_main_gen2 import speak, process_command  # Assuming your script is saved as `main_script.py`

# Function to handle commands from the text input
def handle_command():
    command = entry.get()
    if command:
        try:
            process_command(command)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to process command: {e}")
        finally:
            entry.delete(0, tk.END)  # Clear the input field

# Function to initialize the assistant (mimicking the script's startup)
def initialize_assistant():
    threading.Thread(target=lambda: speak("Initializing Friday....")).start()

# Create the main application window
root = tk.Tk()
root.title("Friday Assistant GUI")

# Input field for commands
entry_label = tk.Label(root, text="Enter your command:")
entry_label.pack(pady=5)
entry = tk.Entry(root, width=50)
entry.pack(pady=5)

# Submit button
submit_button = tk.Button(root, text="Submit", command=handle_command)
submit_button.pack(pady=10)

# Exit button
exit_button = tk.Button(root, text="Exit", command=root.quit)
exit_button.pack(pady=10)

# Initialize the assistant when the GUI starts
initialize_assistant()

# Start the Tkinter event loop
root.mainloop()
