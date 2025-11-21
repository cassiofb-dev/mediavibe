# MediaVibe CLI Implementation Plan

## Goal
Create an interactive Python CLI (`mediavibe.py`) that wraps FFmpeg to perform media conversions and apply audio effects.

## User Review Required
- **FFmpeg Dependency**: The script assumes `ffmpeg` is installed and in the system PATH.
- **Libraries**: Will use standard `argparse`, `subprocess`, `sys`, `os`. Will use `shlex` for safe command building.

## Proposed Changes

### [Project Root]
#### [NEW] [mediavibe.py](file:///home/cassio/Documents/Code/Vibe/mediavibe/mediavibe.py)
- **Main Menu**: Loop with options:
    1. Convert Audio to FLAC
    2. Convert Video to MP4
    3. Apply Audio Effects (Slow, Reverb, 432Hz, 3D, Bass)
    4. Exit
- **Functions**:
    - `convert_audio_flac(input_file)`
    - `convert_video_mp4(input_file)`
    - `apply_effects(input_file, effects_list)`
        - **Slow**: `atempo=0.85`
        - **Reverb**: `aecho=0.8:0.9:1000:0.3`
        - **432Hz**: `asetrate=44100*(432/440),aresample=44100` (Pitch shift without speed change requires complex filters, but `asetrate` changes speed and pitch which is often the desired "vibe". I will implement pitch shift *preserving* tempo using `rubberband` if available or `asetrate` + `atempo` compensation, or just simple resampling for the "slowed" effect. Let's stick to `asetrate` + `atempo` to keep it 432hz but normal speed, or maybe just pitch shift. Actually, "432hz" usually implies retuning. I'll use `asetrate=44100*0.981818,aresample=44100,atempo=1/0.981818` to retune while keeping speed, OR just let it be slow if the user combines it with "Slow".
        - **3D**: `apulsator=mode=sine:hz=0.125` (Auto-panning)
        - **Bass**: `firequalizer=gain_entry='entry(0,10);entry(250,0)'` or simple `bass=g=10`
- **Interaction**:
    - Ask for input file path.
    - Ask for output filename (or auto-generate).

## Verification Plan
### Manual Verification
- Run `python3 mediavibe.py`
- Test each menu option with a dummy file (I will create a dummy wav/mp4 if needed or just dry-run the command printing).
- Verify the generated FFmpeg commands are correct.
