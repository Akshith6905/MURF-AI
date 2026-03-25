# MURF.AI API Usage Documentation

## Overview
This document details the usage of the MURF.AI Text-to-Speech (TTS) API in the LifeLine vision assistant project. MURF.AI converts object descriptions (generated from YOLO vision detection) into spoken audio, providing real-time audio feedback about surroundings.

## API Key Location
The API key is **hardcoded** directly in the source code:

**Key:** `ap2_b4f12080-efec-4156-b73b-92392a8c59ea`

**File:** `vision_to_voice.py`
**Line:** In the `speak(text)` function headers.

```
headers = {
    \"api-key\": \"ap2_b4f12080-efec-4156-b73b-92392a8c59ea\",
    \"Content-Type\": \"application/json\"
}
```

**Now uses .env** (production-ready):

1. `cp .env.example .env`
2. Edit `.env`: `MURF_AI_KEY=ap2_b4f12080-efec-4156-b73b-92392a8c59ea`
3. Code auto-loads `os.getenv("MURF_AI_KEY")` with error if missing.

**Add to .gitignore:**
```
.env
```


## How It's Used
### 1. Trigger Points
- **Manual:** Press SPACEBAR in OpenCV window → generates sentence → calls `speak()`.
- **Assist Mode:** Toggle 'g' key → continuous speaking every 2-5 seconds.

### 2. Full `speak(text)` Function
```python
def speak(text):
    url = \"https://api.murf.ai/v1/speech/generate\"

    headers = {
        \"api-key\": \"ap2_b4f12080-efec-4156-b73b-92392a8c59ea\",
        \"Content-Type\": \"application/json\"
    }

    data = {
        \"voiceId\": \"en-US-natalie\",  # Fixed US English female voice
        \"text\": text
    }

    try:
        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 200:
            audio_url = response.json().get(\"audioFile\")
            # Download audio from URL
            audio_response = requests.get(audio_url)
            filename = \"speech.wav\"  # or .mp3 based on Content-Type
            with open(filename, \"wb\") as f:
                f.write(audio_response.content)
            # Play on macOS
            subprocess.run([\"afplay\", filename])
        else:
            print(\"Murf error:\", response.text)
    except Exception as e:
        print(\"Request failed:\", e)
```

### 3. Text Generation Context
Text input to `speak()` comes from `generate_sentence(objects)`:
```python
def generate_sentence(objects):
    if not objects:
        return \"I don't see anything clearly around you.\"
    if len(objects) == 1:
        return f\"There is {objects[0]}\"
    return \"I can see \" + \", \".join(objects[:-1]) + \" and \" + objects[-1]
```
Objects include position (left/front/right) from YOLO bounding boxes, e.g., \"person on your left\".

## Dependencies
- `requests` library (for API calls)
- `subprocess` + `afplay` (macOS audio playback)
- Generated files: `speech.wav` (overwritten each time)

## Error Handling
- 200 OK: Downloads/plays audio.
- Non-200: Prints error response.
- Exceptions: Prints traceback.

## Files Using MURF.AI
| File | Usage |
|------|--------|
| `vision_to_voice.py` | Primary implementation (`speak()` function) |
| `test_vision.py` | None |

Document complete. For updates, edit this file.
