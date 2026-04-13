"""
Generate Sample Audio File for Testing
Creates a simple synthetic audio file
"""

import numpy as np
import soundfile as sf
from pathlib import Path

def create_sample_audio(duration=5, filename="sample_audio.wav"):
    """
    Create a sample audio file with spoken-like content
    
    Args:
        duration (int): Duration in seconds
        filename (str): Output filename
    """
    
    sr = 16000  # Sample rate
    t = np.linspace(0, duration, int(sr * duration))
    
    # Create a more complex waveform that sounds somewhat like speech
    # Mix multiple frequencies
    audio = np.zeros_like(t)
    
    # Add multiple frequency components
    frequencies = [200, 300, 450, 600, 800]  # Frequency ranges in speech
    
    for i, freq in enumerate(frequencies):
        envelope = np.sin(np.pi * (i + 1) / len(frequencies) * t) ** 2
        component = np.sin(2 * np.pi * freq * t) * envelope
        audio += component / len(frequencies)
    
    # Add some amplitude variation (like speech patterns)
    for i in range(0, len(t), sr // 2):  # Every 0.5 seconds
        audio[i:i+sr] *= np.random.uniform(0.5, 1.0)
    
    # Normalize
    audio = audio / np.max(np.abs(audio)) * 0.95
    
    # Save
    sf.write(filename, audio, sr)
    
    file_size = Path(filename).stat().st_size / 1024
    print(f"\n✓ Sample audio created: {filename}")
    print(f"  Duration: {duration} seconds")
    print(f"  Sample rate: {sr} Hz")
    print(f"  File size: {file_size:.1f} KB")
    print(f"\nYou can now use this file to test:")
    print(f"  - Web app: http://localhost:8502 → Upload {filename}")
    print(f"  - CLI: python main.py transcribe {filename}")
    print(f"  - Python: engine.transcribe('{filename}')")


if __name__ == "__main__":
    import sys
    
    # Check if custom duration provided
    duration = 5 if len(sys.argv) < 2 else int(sys.argv[1])
    
    create_sample_audio(duration=duration)
