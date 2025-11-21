# MediaVibe CLI Walkthrough

I have created the `mediavibe.py` interactive CLI tool.

## Features
- **Audio Conversion**: Converts any supported audio to FLAC.
- **Video Conversion**: Converts video to MP4 (H.264/AAC).
- **Vibe Effects**:
    - **Slow**: 0.85x speed.
    - **Reverb**: Spacious echo effect.
    - **432Hz**: Retunes audio to 432Hz.
    - **3D**: Auto-panning effect.
    - **Bass**: Boosts low frequencies.

## Usage
Run the script from the terminal:
```bash
python3 mediavibe.py
```
Or directly if executable:
```bash
./mediavibe.py
```

Follow the on-screen prompts to select files and apply effects.

## Requirements
- **FFmpeg**: Must be installed and available in your system PATH.
