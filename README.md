# Stream Clipping

--- 

- Auto transforming a long-formed YouTube video to a vertical shorts for Tiktok

---
## 🧠 About

**Stream Clipping** automatically downloads long-form YouTube videos and splits them into multiple short, vertical clips ideal for TikTok, Instagram Reels, or YouTube Shorts.  

It uses:
- 🧩 Scene detection to find natural cut points  
- 🪄 Aspect-ratio correction (16:9 → 9:16)  
- 🗣️ Subtitle overlay and caption extraction

This tool helps content creators **repurpose long videos** into short, viral clips — effortlessly.

---

## ✨ Features

- 🎬 **Auto Scene Detection** — Finds highlight moments automatically  
- 🔊 **Speech Transcription** — Extracts captions using Whisper or OpenAI APIs  
- 📱 **Vertical Format (9:16)** — Perfectly framed for mobile short-form platforms  
- 🪄 **Smart Cropping** — Keeps the speaker in focus  
- ⏱️ **Batch Export** — Generates multiple short clips in one go  
- 🔧 **Customizable** — Set clip length, aspect ratio, and export quality  
---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/USERNAME/youtube-shorts-generator.git](https://github.com/streamvc787-sys/stream_clipping.git
cd stream_clipping
```

### 2️⃣ Install Dependencies
```bash 
pip install -r requirements.txt
```

## 🚀 Usage
### Basic Example
```bash
python main.py --url "https://www.youtube.com/watch?v=XXXXXXXXXXX" --num_clips 5
```

This will
1. Download the video
2. Extract highlights
3. Generate vertical short clips in the `.\output` folder

### Advanced Options
```bash
python main.py \
  --url "https://www.youtube.com/watch?v=XXXXXXXXXXX" \
  --num_clips 5 \
  --reframe_strat sliding \
  --add_caption \
  --output_path ./shorts
```

Option	Description
--url	YouTube video URL
--num_clips	Number of shorts to generate
--min-length	Minimum length of each short (seconds)
--subtitles	Add subtitles (true/false)
--output	Output directory path
