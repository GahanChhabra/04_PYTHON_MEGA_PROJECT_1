import win32gui
import win32con

def close_control_panel():
  """Closes the Control Panel window if it's open."""

  control_panel_hwnd = win32gui.FindWindowEx(None, None, "Control Panel", None)
  if control_panel_hwnd:
    win32gui.SendMessage(control_panel_hwnd, win32con.WM_CLOSE, 0, 0)

if __name__ == "__main__":
  close_control_panel()