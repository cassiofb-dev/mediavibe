#!/usr/bin/env python3
import os
import sys
import subprocess
import shlex

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    print("=" * 40)
    print("   M E D I A  V I B E  C L I")
    print("=" * 40)

def get_input_file():
    while True:
        path = input("\nEnter input file path: ").strip().strip("'").strip('"')
        if os.path.isfile(path):
            return path
        print("File not found. Please try again.")

def run_ffmpeg(command):
    print(f"\nExecuting: {command}")
    try:
        subprocess.run(shlex.split(command), check=True)
        print("\n✅ Operation completed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error occurred: {e}")
    except FileNotFoundError:
        print("\n❌ FFmpeg not found. Please ensure ffmpeg is installed and in your PATH.")
    input("\nPress Enter to continue...")

def convert_audio_flac():
    print("\n--- Convert Audio to FLAC ---")
    infile = get_input_file()
    outfile = os.path.splitext(infile)[0] + ".flac"
    
    cmd = f'ffmpeg -i "{infile}" -c:a flac "{outfile}"'
    run_ffmpeg(cmd)

def convert_video_mp4():
    print("\n--- Convert Video to MP4 ---")
    infile = get_input_file()
    outfile = os.path.splitext(infile)[0] + ".mp4"
    
    # Using standard H.264 and AAC for compatibility
    cmd = f'ffmpeg -i "{infile}" -c:v libx264 -preset medium -crf 23 -c:a aac -b:a 128k "{outfile}"'
    run_ffmpeg(cmd)

def apply_effects():
    print("\n--- Apply Audio Effects ---")
    infile = get_input_file()
    
    print("\nSelect effects to apply (comma separated, e.g., 1,3,5):")
    print("1. Slow (0.85x speed)")
    print("2. Reverb (Spacious echo)")
    print("3. 432Hz (Pitch shift)")
    print("4. 3D (Auto-panning)")
    print("5. Bass Boost")
    
    choices = input("Enter choices: ").split(',')
    filters = []
    
    for choice in choices:
        c = choice.strip()
        if c == '1': # Slow
            filters.append("atempo=0.85")
        elif c == '2': # Reverb
            # aecho=in_gain:out_gain:delays:decays
            filters.append("aecho=0.8:0.9:1000:0.3")
        elif c == '3': # 432Hz
            # Shift pitch from 440 to 432. 
            # asetrate changes speed and pitch. 
            # To preserve speed, we'd need to compensate, but often 432hz vibes imply the slight slow down.
            # However, let's try to be precise: asetrate=44100*(432/440),aresample=44100
            # This results in ~0.98 speed.
            filters.append("asetrate=44100*0.9818,aresample=44100")
        elif c == '4': # 3D
            # apulsator for panning
            filters.append("apulsator=mode=sine:hz=0.125")
        elif c == '5': # Bass
            filters.append("bass=g=10:f=110:w=0.3")
            
    if not filters:
        print("No effects selected.")
        return

    filter_str = ",".join(filters)
    outfile = os.path.splitext(infile)[0] + "_vibed.mp3"
    
    # Re-encoding to mp3 for the output with effects
    cmd = f'ffmpeg -i "{infile}" -af "{filter_str}" "{outfile}"'
    run_ffmpeg(cmd)

def main():
    while True:
        clear_screen()
        print_header()
        print("1. Convert Audio to FLAC")
        print("2. Convert Video to MP4")
        print("3. Apply Audio Effects")
        print("4. Exit")
        
        choice = input("\nSelect an option: ")
        
        if choice == '1':
            convert_audio_flac()
        elif choice == '2':
            convert_video_mp4()
        elif choice == '3':
            apply_effects()
        elif choice == '4':
            print("Exiting...")
            sys.exit(0)
        else:
            input("Invalid option. Press Enter to try again.")

if __name__ == "__main__":
    main()
