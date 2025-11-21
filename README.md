# 🎵 MediaVibe CLI

> **Transform your media with the power of FFmpeg and Python.**  
> *Convert, Enhance, and Vibe.*

MediaVibe is a powerful, interactive Command Line Interface (CLI) tool designed to simplify complex media operations. Whether you need high-quality conversions or want to apply atmospheric audio effects, MediaVibe handles the heavy lifting using the industry-standard FFmpeg engine.

---

## ✨ Features

### 🔄 Media Conversion
- **Audio to FLAC**: Convert your audio files to the lossless FLAC format for pristine quality.
- **Video to MP4**: Optimize video files for compatibility using H.264 video and AAC audio codecs.

### 🎛️ Audio Effects (The "Vibe")
Apply a chain of custom audio filters to create unique soundscapes:
- **🐢 Slowed**: Reduces speed to 85% for a relaxed, chopped-and-screwed feel.
- **🏰 Reverb**: Adds a spacious echo (0.8 in_gain, 0.9 out_gain, 1000ms delay).
- **✨ 432Hz Tuning**: Shifts pitch from standard 440Hz to 432Hz (approx. 0.98x speed/pitch) for a "healing" frequency vibe.
- **🎧 3D Audio**: Auto-panning effect that moves sound around the stereo field (sine wave at 0.125Hz).
- **🔊 Bass Boost**: Enhances low-end frequencies (Gain: 10, Freq: 110Hz).

---

## 🚀 Getting Started

### Prerequisites
1. **Python 3.6+**: Ensure Python is installed on your system.
2. **FFmpeg**: This tool relies on FFmpeg for all media processing.
   - **Linux (Debian/Ubuntu)**: `sudo apt install ffmpeg`
   - **macOS**: `brew install ffmpeg`
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to your PATH.

### Installation
Clone the repository (or download the script):
```bash
git clone https://github.com/yourusername/mediavibe.git
cd mediavibe
```

### Usage
Run the script directly from your terminal:

```bash
python3 mediavibe.py
```

Follow the interactive menu:
1. Select an operation (Convert or Apply Effects).
2. Drag and drop your file into the terminal when prompted for the path.
3. If applying effects, enter the numbers corresponding to the desired effects (comma-separated, e.g., `1, 3, 5`).

---

## 🛠️ Technical Details

MediaVibe constructs complex FFmpeg filter chains based on your selections.
- **432Hz Logic**: Uses `asetrate=44100*0.9818,aresample=44100` to mathematically shift the pitch while maintaining the sample rate.
- **3D Panning**: Utilizes the `apulsator` filter to create a binaural moving effect.
- **Video Conversion**: Enforces `libx264` with `preset medium` and `crf 23` for a balance of quality and file size.

---

## 📂 Project Structure

```
mediavibe/
├── artifacts/          # Project planning and documentation
│   ├── plan.md
│   ├── tasks.md
│   └── walkthrough.md
├── mediavibe.py        # Main CLI application entry point
├── .gitignore          # Git configuration
└── README.md           # You are here
```

---

## 📄 License
This project is open-source and available for personal and educational use.
