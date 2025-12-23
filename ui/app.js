    const recordBtn = document.getElementById("recordBtn");
    const stopBtn = document.getElementById("stopBtn");
    const textBox = document.getElementById("textBox");
    const commandBox = document.getElementById("commandBox");

    const socket = new WebSocket("ws://localhost:8765");

    socket.onopen = () => {
    console.log("Connected to Voice Server");
    // socket.send("GET_LATEST_COMMAND");
    };

    socket.onmessage = (event) => {
    const data = JSON.parse(event.data);
    console.log(data);
    if(data.latest_command){
        textBox.innerText = data.latest_command.raw_text || "---";
        commandBox.innerText = data.latest_command.command || "---";
    }

    recordBtn.disabled = false;
    recordBtn.innerText = "Start Recording";

    stopBtn.disabled = true;
    };

    recordBtn.onclick = () => {
    recordBtn.disabled = true;
    recordBtn.innerText = "Recording...";
    stopBtn.disabled = false;

    socket.send("START_RECORD");
    };

    stopBtn.onclick = () => {
    socket.send("STOP_RECORD");
    recordBtn.disabled = false;
    recordBtn.innerText = "Start Recording";
    stopBtn.disabled = true;
    };
