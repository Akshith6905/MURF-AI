<<<<<<< HEAD
# MURF-AI
=======
# 🚀 LifeLine Vision Assistant

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Ultralytics](https://img.shields.io/badge/Ultralytics-YOLOv8-orange.svg)](https://ultralytics.com)

## 🌟 Description
**LifeLine** is a real-time **Vision-to-Voice Assistant** that uses **YOLOv8** for object detection on your webcam feed and converts descriptions to **spoken audio** using Murf.AI TTS. Perfect for accessibility, guidance, or hands-free environment awareness.

**Detects objects → Generates natural sentences → Speaks descriptions aloud** (e.g., \"There is a person on your left\").

## ✨ Features
- 🎥 Real-time webcam object detection with YOLOv8 (nano/small/medium models)
- 🗣️ Text-to-Speech with Murf.AI (natural US English voice)
- 🎤 Optional Speech-to-Text with Whisper (voice commands future-ready)
- 📍 **Position-aware**: Left/center/right object localization
- ⌨️ **Controls**: SPACE (speak once), `g` (toggle continuous assist mode), `q` (quit)
- 💻 macOS optimized (afplay playback, ffmpeg recording)
- 🔒 API docs: [MURF_AI_USAGE.md](MURF_AI_USAGE.md)

## 🚀 Quick Start
1. **Clone & Install**
   ```bash
   git clone <repo>
   cd LifeLine
   pip install ultralytics opencv-python requests openai-whisper
   ```

2. **Download YOLOv8 Models** (pick one):
   ```bash
   # Recommended: medium
   wget https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8m.pt
   
   # Alternatives:
   wget https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8n.pt  # Fastest
   wget https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8s.pt  # Balanced
   ```

3. **Setup .env** (API Key masking)
   ```
   cp .env.example .env
   # Edit .env with your Murf.AI key
   ```
   4. **Murf.AI API Key** ⚠️ **Required**
   - See [MURF_AI_USAGE.md](MURF_AI_USAGE.md)

4. **Run**
   ```bash
   python vision_to_voice.py
   ```

## 🎮 Usage
- **SPACEBAR**: Speak current surroundings
- **`g`**: Toggle **Assist Mode** (auto-speaks every 2-5s)
- **`q`**: Quit
- OpenCV window shows detections with controls overlay.

**Example Output:**
```
🔊 Playing audio...
You said: (if voice input)
I can see cup in front of you and person on your right
```

## 📱 Demo
*(Add GIF/video of SPACE press → speech here)*

## 🛠️ Dependencies
| Package | Purpose |
|---------|---------|
| `ultralytics` | YOLOv8 object detection |
| `opencv-python` | Webcam & visualization |
| `requests` | Murf.AI API |
| `openai-whisper` | Speech-to-text (Whisper base) |
| `ffmpeg` | Audio recording (macOS: `brew install ffmpeg`) |

**macOS Audio:** Built-in `afplay`.

## 🔑 API Keys & Config
- **Murf.AI**: TTS – [Full Guide](MURF_AI_USAGE.md)
- No other external APIs.

## 🐛 Troubleshooting
- **No audio?** Check Murf.AI key, internet. macOS: `afplay speech.wav`.
- **Models missing?** wget links above.
- **High CPU?** Use `yolov8n.pt`.
- **Permissions:** Allow camera/mic access.

## 📁 Files
| File | Description |
|------|-------------|
| `vision_to_voice.py` | Main app |
| `test_vision.py` | Simple YOLO test |
| `yolov8*.pt` | Detection models |
| `MURF_AI_USAGE.md` | API details |
| `TODO.md` | Original tasks |
| `TODO_README.md` | This README work |

## 🤝 Contributing
1. Fork repo
2. `git checkout -b feature`
3. PR to `main`

## 📄 License
MIT – See [LICENSE](LICENSE) (create if needed).

## 🙏 Acknowledgments
- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- [Murf.AI](https://murf.ai)
- [OpenAI Whisper](https://github.com/openai/whisper)

**⭐ Star on GitHub if useful!**

>>>>>>> 38adab5 (Initial commit)
