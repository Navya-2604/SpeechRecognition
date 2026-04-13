"""
Simple Audio Recording Tool
Quick and easy way to record audio
"""

import os
import sys

# Add Homebrew to PATH for ffmpeg
homebrew_paths = ["/opt/homebrew/bin", "/opt/homebrew/sbin", "/usr/local/bin"]
current_path = os.environ.get('PATH', '')
for path in homebrew_paths:
    if path not in current_path:
        os.environ['PATH'] = f"{path}:{current_path}"

import sounddevice as sd
import soundfile as sf
import numpy as np
from datetime import datetime

def record_audio_simple(duration=10, output_file=None):
    """
    Record audio from microphone
    
    Args:
        duration (int): Recording duration in seconds
        output_file (str): Output filename (auto-generated if None)
    
    Returns:
        str: Path to saved audio file
    """
    
    if output_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"recording_{timestamp}.wav"
    
    sample_rate = 16000
    
    print(f"\n🎤 Recording for {duration} seconds...")
    print("Speak clearly into your microphone")
    print("(Press Ctrl+C to stop early)\n")
    
    try:
        # Record audio
        audio = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype=np.float32
        )
        
        # Wait for recording to finish
        sd.wait()
        
        # Save to file
        sf.write(output_file, audio, sample_rate)
        
        print("✓ Recording complete!")
        print(f"📁 Saved: {output_file}")
        
        # Calculate file size
        import os
        file_size = os.path.getsize(output_file) / 1024
        print(f"📊 File size: {file_size:.1f} KB\n")
        
        print("Next steps:")
        print(f"1. Web app: Upload {output_file} at http://localhost:8502")
        print(f"2. CLI: python main.py transcribe {output_file}")
        print(f"3. Python: engine.transcribe('{output_file}')\n")
        
        return output_file
    
    except KeyboardInterrupt:
        print("\n⏹️  Recording stopped by user")
        return None
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None


if __name__ == "__main__":
    import sys
    
    # Get duration from command line (default 10 seconds)
    duration = 10 if len(sys.argv) < 2 else int(sys.argv[1])
    
    print("\n" + "🎤 AUDIO RECORDER 🎤".center(50))
    print("="*50)
    
    record_audio_simple(duration=duration)
