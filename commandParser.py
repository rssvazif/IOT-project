import re
from config import WakeWords

def has_wake_word(text):
    text = text.lower()
    if (WakeWords[0].lower() in text) or (WakeWords[1] in text):
        return True
    # return any(w in text for w in WakeWords)

def parse_command(text):
    text = text.lower()

    # if not has_wake_word(text):
    #     return None

    if "light" in text or "چراغ" in text:
        if "on" in text or "روشن" in text:
            return "LIGHT_ON"
        if "off" in text or "خاموش" in text:
            return "LIGHT_OFF"

    if "window" in text or "پنجره" in text:
        if "open" in text or "باز" in text:
            return "WINDOW_OPEN"
        if "close" in text or "بسته" in text:
            return "WINDOW_CLOSE"

    if "fan" in text or "تهویه" in text:
        if "on" in text or "روشن" in text:
            return "FAN_ON"
        if "off" in text or "خاموش" in text:
            return "FAN_OFF"

    return "UNKNOWN"
