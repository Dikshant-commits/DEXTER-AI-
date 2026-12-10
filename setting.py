import os
import ctypes
import pyautogui

# Project root directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Disable PyAutoGUI artificial delays so OS commands execute with minimal latency
pyautogui.PAUSE = 0
pyautogui.FAILSAFE = False

IS_WIN = os.name == "nt"

# High-DPI Awareness: ensures exact 1:1 pixel accuracy on 1080p, 2K, and 4K displays
if IS_WIN:
    user32 = ctypes.windll.user32
    try:
        user32.SetProcessDPIAware()
    except Exception:
        pass
    SCREEN_W = user32.GetSystemMetrics(0)
    SCREEN_H = user32.GetSystemMetrics(1)
else:
    user32 = None
    SCREEN_W, SCREEN_H = pyautogui.size()

# Camera & active tracking box settings
CAM_WIDTH = 640
CAM_HEIGHT = 480
CAM_FPS = 30
MARGIN_X = 110
MARGIN_Y = 85

# Gesture timing & threshold settings
CROSS_HOLD_TARGET = 16
PINCH_HOLD_SECONDS = 0.55
PINCH_CONFIRM_FRAMES = 2
PINCH_ENTER_RATIO = 0.34
PINCH_EXIT_RATIO = 0.46
PINCH_MIN_ENTER_DIST = 0.032
PINCH_MIN_EXIT_DIST = 0.042
SCROLL_DEADZONE = 0.032
SCROLL_HOLD_SEC = 0.18
SCROLL_INTERVAL_SEC = 0.09
SCROLL_AMOUNT = 180
VOLUME_HOLD_SEC = 0.25
VOLUME_REPEAT_SEC = 0.18
LATCHED_HOLD_SEC = 0.35
DEFAULT_COOLDOWN_SEC = 0.80
CLICK_COOLDOWN_SEC = 0.40
GLOBAL_ACTION_COOLDOWN_SEC = 0.80
FLICKER_RESET_FRAMES = 3

WINDOW_TITLE = "Dexter AI"
REPORT_FILENAME = "dexter_session_analysis.txt"
