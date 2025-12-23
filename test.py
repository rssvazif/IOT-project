import os
import whisper

os.environ["PATH"] += os.pathsep + r'C:\ffmpeg\bin'

model = whisper.load_model("base")
result = model.transcribe("record_7b1b164e-61ea-4f8e-b0db-65e009732156.wav")
print(result["text"])