import psutil
import win32gui
import win32con

def close_control_panel():
    """Closes the Control Panel window if it's open."""
    try:
        control_panel_hwnd = win32gui.FindWindow(None, "Control Panel")
        if control_panel_hwnd:  # If Control Panel window is found
            win32gui.SendMessage(control_panel_hwnd, win32con.WM_CLOSE, 0, 0)
            print("Control Panel has been closed.")
        else:
            print("Control Panel is not open.")
    except Exception as e:
        print(f"Failed to close Control Panel. Error: {e}")

def close_application(app_name):
    """Closes applications based on user commands using psutil for other apps."""
    try:
        # Map application names to their process names
        process_map = {
            "file explorer": "explorer.exe",
            "firefox": "firefox.exe",
            "fortnite": "FortniteClient-Win64-Shipping.exe",
        }

        # If app_name is Control Panel, handle it separately
        if app_name == "control panel":
            close_control_panel()
            return

        # Get the process name from the process map
        process_name = process_map.get(app_name.lower())

        if process_name:
            # Iterate over running processes and kill matching processes
            for proc in psutil.process_iter(['pid', 'name']):
                if proc.info['name'].lower() == process_name.lower():
                    proc.kill()
                    print(f"{app_name} has been closed.")
                    return
            print(f"{app_name} is not running.")
        else:
            print(f"Sorry, I don't know how to close {app_name}.")
    except Exception as e:
        print(f"Failed to close {app_name}. Error: {e}")

# Example usage:
if __name__ == "__main__":
    close_application("control panel")
    close_application("firefox")
    close_application("file explorer")
    close_application("fortnite")
