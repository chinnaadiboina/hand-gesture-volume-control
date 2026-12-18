# Hand Gesture Volume Control

Use a Windows PC with a webcam and 64-bit Python 3.11. Start with speakers at low volume. Show one open palm facing the camera. Move your thumb and index finger together for lower volume or apart for higher volume. Check the target before pressing Space to enable changes. Space pauses control and losing tracking also pauses it. Press Q to exit. The last system volume stays set.

OpenCV reads camera frames locally. MediaPipe locates landmarks 4 and 8. The program divides their distance by wrist-to-middle-knuckle distance to reduce sensitivity to camera distance. Pycaw adjusts the default playback device gradually. The automated test covers mapping only. Check camera and audio on Windows.

## Run in Windows Command Prompt

Install Python 3.11 and open Command Prompt in the extracted folder containing app.py.

```bat
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python test_app.py
python app.py
```

The test exits silently on success. Use Ctrl+C in the terminal to stop the process.
