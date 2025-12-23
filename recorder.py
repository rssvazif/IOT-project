# import sounddevice as sd
# from scipy.io.wavfile import write
# import uuid

# def record_audio(duration=5, fs=16000):
#     filename = f"record_{uuid.uuid4()}.wav"
#     print(f"Recording audio to {filename}...")

#     # ست کردن hostapi به WASAPI
#     wasapi = None
#     for i, api in enumerate(sd.query_hostapis()):
#         if 'WASAPI' in api['name']:
#             wasapi = i
#             break

#     if wasapi is None:
#         print("WASAPI not found, using default")
#         device_index = 3  # fallback
#     else:
#         # پیدا کردن device ورودی داخل WASAPI
#         devices = sd.query_devices()
#         device_index = None
#         for i, d in enumerate(devices):
#             if d['hostapi'] == wasapi and d['max_input_channels'] > 0:
#                 device_index = i
#                 break
#         if device_index is None:
#             raise Exception("No input device found in WASAPI")

#     print(f"Using device index {device_index} for recording")

#     sd.default.device = (device_index, None)
#     recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
#     sd.wait()
#     write(filename, fs, recording)
#     print(f"Finished recording: {filename}")
#     return filename


# def stop_recording():
#     sd.stop() 



import sounddevice as sd
from scipy.io.wavfile import write
import uuid
import numpy as np

def record_audio(duration=5, fs=16000):
    filename = f"record_{uuid.uuid4()}.wav"
    print(f"Recording {duration}s...")
    
    # ضبط صدا
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait() # منتظر بمان تا ضبط تمام شود
    
    # ذخیره فایل (تبدیل به فرمت استاندارد ۱۶ بیتی)
    write(filename, fs, (recording * 32767).astype(np.int16))
    return filename