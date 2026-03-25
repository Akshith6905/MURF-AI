import cv2
from ultralytics import YOLO
import requests
import os
import subprocess
import whisper
import time

model = YOLO("yolov8m.pt")
speech_model = whisper.load_model("base")

def speak(text):
    api_key = os.getenv("ap2_b4f12080-efec-4156-b73b-92392a8c59ea")
    if not api_key:
        print("ERROR: Set MURF_AI_KEY in .env (cp .env.example .env)")
        return
    
    url = "https://api.murf.ai/v1/speech/generate"

    headers = {
        "api-key": api_key,
        "Content-Type": "application/json"
    }

    data = {
        "voiceId": "en-US-natalie",
        "text": text
    }

    try:
        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 200:
            audio_url = response.json().get("audioFile")

            if not audio_url:
                print("No audio URL received")
                return

            print("🔊 Playing audio...")

            # download audio safely
            audio_response = requests.get(audio_url)
            if audio_response.status_code != 200:
                print("Failed to download audio")
                return

            content_type = audio_response.headers.get("Content-Type", "")

            if "wav" in content_type:
                filename = "speech.wav"
            else:
                filename = "speech.mp3"

            with open(filename, "wb") as f:
                f.write(audio_response.content)

            # play audio (Mac) using subprocess (more reliable)
            subprocess.run(["afplay", filename])
        else:
            print("Murf error:", response.text)
    except Exception as e:
        print("Request failed:", e)

def listen():
    print("🎤 Listening...")

    os.system("say 'Ask your question'")  # optional prompt

    # record audio using system mic (Mac)
    os.system("ffmpeg -y -f avfoundation -i :0 -t 3 input.wav")

    try:
        result = speech_model.transcribe("input.wav")
        text = result["text"].lower()
        print("You said:", text)
        return text
    except Exception as e:
        print("Speech recognition failed:", e)
        return ""

def generate_sentence(objects):
    if not objects:
        return "I don't see anything clearly around you."

    if len(objects) == 1:
        return f"There is {objects[0]}"

    return "I can see " + ", ".join(objects[:-1]) + " and " + objects[-1]

speak("Vision assistant is ready. Press space to know what is in front of you.")

cap = cv2.VideoCapture(0)
last_spoken = ""
assist_mode = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)

    h, w, _ = frame.shape
    objects = []

    for r in results:
        for box in r.boxes:
            conf = float(box.conf[0])
            if conf < 0.6:
                continue

            cls = int(box.cls[0])
            label = model.names[cls]

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            center_x = (x1 + x2) // 2

            if center_x < w * 0.33:
                position = "on your left"
            elif center_x < w * 0.66:
                position = "in front of you"
            else:
                position = "on your right"

            objects.append(f"{label} {position}")

    objects = list(set(objects))  # remove duplicates

    sentence = ""

    annotated_frame = results[0].plot()
    if assist_mode:
        sentence = generate_sentence(objects)
        if sentence != last_spoken:
            speak(sentence)
            last_spoken = sentence

            # adaptive delay based on number of detected objects
            delay = min(5, max(2, len(objects)))
            time.sleep(delay)

    cv2.putText(annotated_frame, "Press SPACE to hear surroundings", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                (0, 255, 0), 2)
    cv2.imshow("Vision Assistant", annotated_frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord(' '):  # SPACEBAR pressed
        sentence = generate_sentence(objects)
        print(sentence)

        if sentence != last_spoken:
            speak(sentence)
            last_spoken = sentence

    elif key == ord('g'):  # toggle guidance mode
        assist_mode = not assist_mode
        if assist_mode:
            speak("Guidance mode activated")
        else:
            speak("Guidance mode turned off")

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()