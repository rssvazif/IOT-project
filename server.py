import asyncio
import json
import whisper
import os
import websockets
import uuid
from recorder import record_audio
from commandParser import parse_command
from repository import insertCommand, getCommands

# تنظیم مسیر ffmpeg به صورت کدنویسی شده برای اطمینان
os.environ["PATH"] += os.pathsep + r'C:\ffmpeg\bin'

print("Loading Whisper model...")
model = whisper.load_model("base")

async def handle_client(websocket):
    print("Client connected")
    # get data from cloud and send to client 
    async for message in websocket:
        # if message == "GET_LATEST_COMMAND":
        #     try: 
        #         latest_command = await getCommands()
        #         await websocket.send(json.dumps({"latest_command": latest_command}))
        #     except Exception as e:
        #         print(f"Error fetching latest command: {e}")
        #         await websocket.send(json.dumps({"error": str(e)}))
        if message == "START_RECORD":
            try:
               
                audio_file = record_audio(duration=5)
                
                print("Transcribing...")
                loop = asyncio.get_running_loop()
                result = await loop.run_in_executor(None, lambda: model.transcribe(audio_file, fp16=False))
                
                text = result["text"].strip()
                command = parse_command(text)

                commandId = str(uuid.uuid4())
                data = {
                    "id": commandId,
                    "raw_text": text,
                    "command": command,
                }
                await asyncio.gather(
                    send_command(command),
                    insertCommand(data)
                )

                if os.path.exists(audio_file):
                    os.remove(audio_file)

            except Exception as e:
                print(f"Error: {e}")
                await websocket.send(json.dumps({"error": str(e)}))


async def send_command(command):
    uri = "ws://192.168.137.244:81"
    async with websockets.connect(uri) as websocket:
        await websocket.send(command)
        response = await websocket.recv()
        print("ESP32:", response)

async def main():
    async with websockets.serve(handle_client, "0.0.0.0", 8765):
        print("Voice Server Running on ws://localhost:8765")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())