import ctypes
import os
import time
import pyautogui

from config import BASE_DIR, IS_WIN, SCREEN_H, SCREEN_W, user32


def move_mouse(x, y):
    """Moves OS cursor instantaneously via direct Win32 SetCursorPos API."""
    ix = max(0, min(SCREEN_W - 1, int(x)))
    iy = max(0, min(SCREEN_H - 1, int(y)))
    if IS_WIN:
        user32.SetCursorPos(ix, iy)
    else:
        pyautogui.moveTo(ix, iy)


def click_mouse(btn="left"):
    """Fires hardware-level Left or Right mouse click with a short press pulse for OS reliability."""
    if IS_WIN:
        down_code, up_code = (0x0002, 0x0004) if btn == "left" else (0x0008, 0x0010)
        user32.mouse_event(down_code, 0, 0, 0, 0)
        time.sleep(0.015)
        user32.mouse_event(up_code, 0, 0, 0, 0)
    else:
        pyautogui.click() if btn == "left" else pyautogui.rightClick()


def drag_mouse(down=True):
    """Holds or releases primary mouse button for smooth Drag & Drop."""
    if IS_WIN:
        user32.mouse_event(0x0002 if down else 0x0004, 0, 0, 0, 0)
    else:
        pyautogui.mouseDown() if down else pyautogui.mouseUp()


def scroll_mouse(amount):
    """Dispatches smooth vertical wheel scroll events (+up / -down)."""
    if IS_WIN:
        delta = ctypes.c_ulong(int(amount) & 0xFFFFFFFF).value
        user32.mouse_event(0x0800, 0, 0, delta, 0)
    else:
        pyautogui.scroll(int(amount))


def press_media(action):
    """Triggers Windows Virtual-Key hardware media events (Volume +, Volume -, Mute, Play/Pause)."""
    if IS_WIN:
        vk_map = {
            "up": 0xAF,     # VK_VOLUME_UP
            "down": 0xAE,   # VK_VOLUME_DOWN
            "mute": 0xAD,   # VK_VOLUME_MUTE
            "play": 0xB3,   # VK_MEDIA_PLAY_PAUSE
        }
        vk = vk_map[action]
        user32.keybd_event(vk, 0, 0, 0)
        time.sleep(0.005)
        user32.keybd_event(vk, 0, 2, 0)
    else:
        key_map = {
            "up": "volumeup",
            "down": "volumedown",
            "mute": "volumemute",
            "play": "playpause",
        }
        pyautogui.press(key_map[action])


def run_shortcut(name):
    """Executes presentation slides, desktop toggle, and timestamped screenshot capture."""
    if name == "next":
        pyautogui.press("right")
    elif name == "prev":
        pyautogui.press("left")
    elif name == "desktop":
        pyautogui.hotkey("win", "d")
    elif name == "shot":
        filename = os.path.join(BASE_DIR, f"dexter_shot_{int(time.time())}.png")
        pyautogui.screenshot(filename)
