#!/usr/bin/env python3
"""
Simple Audio Transcription Helper
Easy way to transcribe any audio file
"""

import os
import sys
from pathlib import Path

# Add Homebrew to PATH for ffmpeg
homebrew_paths = ["/opt/homebrew/bin", "/opt/homebrew/sbin", "/usr/local/bin"]
current_path = os.environ.get('PATH', '')
for path in homebrew_paths:
    if path not in current_path:
        os.environ['PATH'] = f"{path}:{current_path}"

from speech_recognition_engine import SpeechRecognitionEngine
import glob

def find_latest_audio():
    """Find the most recently modified audio file"""
    audio_files = glob.glob("*.wav") + glob.glob("*.mp3") + glob.glob("*.m4a") + glob.glob("*.flac")
    
    if not audio_files:
        return None
    
    # Get the most recently modified file
    latest = max(audio_files, key=os.path.getmtime)
    return latest


def transcribe_audio(filename=None, model_size="base"):
    """
    Transcribe audio file
    
    Args:
        filename (str): Audio filename (uses latest if None)
        model_size (str): Model size (tiny, base, small, medium, large)
    """
    
    # Find file
    if filename is None:
        filename = find_latest_audio()
        if filename is None:
            print("❌ No audio files found in current directory")
            print("\nCreate audio first:")
            print("  - python quick_record.py 10")
            print("  - python generate_sample_audio.py 5")
            return
        print(f"Using latest audio file: {filename}\n")
    
    # Check file exists
    if not os.path.exists(filename):
        print(f"❌ File not found: {filename}")
        return
    
    # Get file info
    file_size = os.path.getsize(filename) / 1024
    print(f"📁 File: {filename}")
    print(f"📊 Size: {file_size:.1f} KB")
    print(f"🤖 Model: {model_size}\n")
    
    # Transcribe
    try:
        engine = SpeechRecognitionEngine(model_size=model_size)
        
        # Get language names mapping
        language_names = engine.get_supported_languages()
        
        result = engine.transcribe(filename)
        
        # Get full language name
        lang_code = result['language'].lower()
        lang_name = language_names.get(lang_code, result['language']).title()
        
        print("✓ Transcription Complete!\n")
        print(f"🌍 Language: {lang_name} ({lang_code.upper()})")
        print("\n" + "="*60)
        print(result['text'])
        print("="*60 + "\n")
        
        # Save to file
        output_file = Path(filename).stem + "_transcription.txt"
        with open(output_file, 'w') as f:
            f.write(result['text'])
        
        print(f"💾 Saved to: {output_file}")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def main():
    """Main entry point"""
    print("\n" + "🎤 AUDIO TRANSCRIPTION 🎤".center(50))
    print("="*50)
    
    filename = None
    model_size = "base"
    
    # Parse arguments
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    
    if len(sys.argv) > 2:
        model_size = sys.argv[2]
    
    transcribe_audio(filename, model_size)


if __name__ == "__main__":
    main()
