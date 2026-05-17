"""
System Commands
Handles OS-level automation: opening apps, screenshots, system info, volume.
"""
import datetime
import os
import platform
import subprocess
import sys

import psutil

from config.settings import APP_MAP, SCREENSHOT_DIR
from utils.logger import logger

OS = platform.system()  # 'Windows' | 'Darwin' | 'Linux'


class SystemCommands:
    """Executes OS automation commands triggered by intent classification."""

    # ------------------------------------------------------------------
    # App launching
    # ------------------------------------------------------------------

    def open_application(self, text: str) -> str:
        """
        Extract an app name from user text and launch it.

        Args:
            text: Raw user command (e.g. 'open notepad').

        Returns:
            Human-readable result string.
        """
        app_name = self._extract_app_name(text)
        if not app_name:
            return "I couldn't figure out which application to open. Please try again."

        executable = APP_MAP.get(app_name.lower())
        if not executable:
            return f"I don't know how to open '{app_name}'. You can add it to config/settings.py."

        try:
            if OS == "Windows":
                os.startfile(executable)
            elif OS == "Darwin":
                subprocess.Popen(["open", "-a", executable])
            else:
                subprocess.Popen([executable])
            logger.info(f"Opened application: {executable}")
            return f"Opening {app_name}."
        except Exception as e:
            logger.error(f"Failed to open {executable}: {e}")
            return f"Sorry, I couldn't open {app_name}. Error: {e}"

    def _extract_app_name(self, text: str) -> str | None:
        """Pull the app name from commands like 'open notepad' or 'launch chrome'."""
        trigger_words = ["open", "launch", "start", "run", "execute"]
        words = text.lower().split()
        for i, word in enumerate(words):
            if word in trigger_words and i + 1 < len(words):
                return " ".join(words[i + 1:])
        return None

    # ------------------------------------------------------------------
    # Date & Time
    # ------------------------------------------------------------------

    def get_time(self) -> str:
        now = datetime.datetime.now()
        return f"The current time is {now.strftime('%I:%M %p')}."

    def get_date(self) -> str:
        today = datetime.date.today()
        return f"Today is {today.strftime('%A, %B %d, %Y')}."

    # ------------------------------------------------------------------
    # System Information
    # ------------------------------------------------------------------

    def get_system_info(self) -> str:
        """Return a summary of CPU, RAM, and disk usage."""
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory()
        disk = psutil.disk_usage("/")

        info = (
            f"CPU usage is {cpu}%. "
            f"RAM: {ram.percent}% used ({self._bytes_to_gb(ram.used)} GB of {self._bytes_to_gb(ram.total)} GB). "
            f"Disk: {disk.percent}% used ({self._bytes_to_gb(disk.used)} GB of {self._bytes_to_gb(disk.total)} GB)."
        )
        logger.info(f"System info: {info}")
        return info

    def _bytes_to_gb(self, b: int) -> str:
        return f"{b / (1024 ** 3):.1f}"

    # ------------------------------------------------------------------
    # Screenshot
    # ------------------------------------------------------------------

    def take_screenshot(self) -> str:
        """Take a screenshot and save to SCREENSHOT_DIR."""
        try:
            import pyautogui  # optional dependency
            os.makedirs(SCREENSHOT_DIR, exist_ok=True)
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(SCREENSHOT_DIR, f"screenshot_{timestamp}.png")
            pyautogui.screenshot(filename)
            logger.info(f"Screenshot saved: {filename}")
            return f"Screenshot saved to {filename}."
        except ImportError:
            return "Screenshot feature requires pyautogui. Run: pip install pyautogui"
        except Exception as e:
            logger.error(f"Screenshot failed: {e}")
            return f"Failed to take screenshot: {e}"

    # ------------------------------------------------------------------
    # Volume (Windows only for now)
    # ------------------------------------------------------------------

    def adjust_volume(self, text: str) -> str:
        """Handle volume up / down / mute commands."""
        text = text.lower()
        if OS != "Windows":
            return "Volume control via voice is currently supported on Windows only."

        try:
            from ctypes import cast, POINTER
            from comtypes import CLSCTX_ALL
            from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume  # type: ignore

            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))

            if "mute" in text:
                volume.SetMute(1, None)
                return "Volume muted."
            elif "unmute" in text:
                volume.SetMute(0, None)
                return "Volume unmuted."
            elif "louder" in text or "increase" in text or "up" in text:
                current = volume.GetMasterVolumeLevelScalar()
                volume.SetMasterVolumeLevelScalar(min(1.0, current + 0.1), None)
                return "Volume increased."
            elif "quieter" in text or "decrease" in text or "down" in text:
                current = volume.GetMasterVolumeLevelScalar()
                volume.SetMasterVolumeLevelScalar(max(0.0, current - 0.1), None)
                return "Volume decreased."
        except Exception as e:
            logger.warning(f"Volume control error: {e}")
            return "Volume control unavailable. pycaw may need to be installed."

        return "I didn't understand the volume command."
