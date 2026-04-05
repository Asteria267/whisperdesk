# WhisperDesk - Day 9
#hi ciggaa😛

Talk to your laptop and it types what you say. No internet. No cloud. Fully offline.

## How it works
Your mic records 5 seconds of audio as 80,000 numbers (16,000 per second).
Whisper — an AI model running on YOUR CPU — reads those numbers and figures out what words they represent.
pyautogui then types those words wherever your cursor is. Like a ghost typist living in your laptop.

  How to run
pip install faster-whisper sounddevice pyautogui numpy
python whisper_desk.py

 How to use
1. Run the script
2. Press ENTER to start recording
3. Speak clearly for 5 seconds
4. Click where you want the text (you get 3 seconds)
5. Watch it type automatically

 Commands
- ENTER → record and type
- s 10 → change recording to 10 seconds
- notype → transcribe only, don't type
- q → quit

 Hardware concept
Your mic is an analog sensor converting air pressure to voltage.
sounddevice digitizes that voltage at 16,000 samples/second (ADC).
Whisper runs inference on your CPU — same as edge AI on a microcontroller with no internet.
Your laptop = the edge device.

 Common fixes
- Nothing transcribed → speak louder, closer to mic
- Wrong words → switch to base model (change MODEL_SIZE = "base")
- pyautogui not typing → click the target window during the 3 second countdown

Built for Day 9 of Build Core'd Orcas 🐋
