"""
Audio Recording Script
Record audio from microphone and save to file
"""

import sounddevice as sd
import soundfile as sf
import numpy as np
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AudioRecorder:
    """Record audio from microphone"""

    def __init__(self, sample_rate=16000, channels=1):
        """
        Initialize recorder
        
        Args:
            sample_rate (int): Sample rate in Hz
            channels (int): Number of channels (1 for mono, 2 for stereo)
        """
        self.sample_rate = sample_rate
        self.channels = channels
        logger.info(f"Recorder initialized: {sample_rate}Hz, {channels} channel(s)")

    def record(self, duration, output_file=None):
        """
        Record audio from microphone
        
        Args:
            duration (int): Recording duration in seconds
            output_file (str): Optional file to save recording
            
        Returns:
            np.array: Audio data
        """
        try:
            print(f"\n🎤 Recording for {duration} seconds...")
            print("Press Ctrl+C to stop early\n")
            
            audio = sd.rec(
                int(duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=self.channels,
                dtype=np.float32
            )
            sd.wait()
            
            print("✓ Recording complete!\n")
            
            if output_file:
                sf.write(output_file, audio, self.sample_rate)
                logger.info(f"Audio saved to {output_file}")
                return output_file
            
            return audio
            
        except KeyboardInterrupt:
            print("\n⚠️  Recording stopped by user")
            return None
        except Exception as e:
            logger.error(f"Recording failed: {str(e)}")
            raise

    def record_until_silence(self, output_file, silence_threshold=0.02, silence_duration=1.5):
        """
        Record until silence is detected
        
        Args:
            output_file (str): File to save recording
            silence_threshold (float): Threshold for silence detection
            silence_duration (float): Duration of silence to trigger stop (seconds)
        """
        try:
            print("\n🎤 Recording (will stop after 1.5s of silence)...")
            print("Speak now...\n")
            
            frames = []
            silence_frames = 0
            silence_threshold_frames = int(silence_duration * self.sample_rate)
            
            # Record in chunks
            chunk_size = int(0.1 * self.sample_rate)  # 100ms chunks
            
            with sd.InputStream(samplerate=self.sample_rate, channels=self.channels) as stream:
                while True:
                    chunk, _ = stream.read(chunk_size)
                    frames.append(chunk)
                    
                    # Check if chunk is silent
                    rms = np.sqrt(np.mean(chunk ** 2))
                    
                    if rms < silence_threshold:
                        silence_frames += chunk_size
                        if silence_frames > silence_threshold_frames:
                            print("✓ Silence detected - recording stopped!\n")
                            break
                    else:
                        silence_frames = 0
            
            audio = np.concatenate(frames)
            sf.write(output_file, audio, self.sample_rate)
            logger.info(f"Audio saved to {output_file}")
            return output_file
            
        except Exception as e:
            logger.error(f"Recording failed: {str(e)}")
            raise


def interactive_recording():
    """Interactive recording interface"""
    print("\n" + "🎤 AUDIO RECORDER 🎤".center(60))
    print("="*60)
    
    recorder = AudioRecorder(sample_rate=16000, channels=1)
    
    while True:
        print("\nOptions:")
        print("1. Record for fixed duration")
        print("2. Record until silence")
        print("3. Exit")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            try:
                duration = int(input("Duration (seconds): "))
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_file = f"recording_{timestamp}.wav"
                
                recorder.record(duration, output_file)
                
            except ValueError:
                print("❌ Invalid input")
        
        elif choice == "2":
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"recording_{timestamp}.wav"
            recorder.record_until_silence(output_file)
        
        elif choice == "3":
            print("\nGoodbye! 👋\n")
            break
        
        else:
            print("❌ Invalid option")


def quick_record_example():
    """Quick recording example"""
    print("\n" + "🎤 QUICK RECORDING EXAMPLE 🎤".center(60))
    print("="*60 + "\n")
    
    recorder = AudioRecorder()
    
    # Record 5 seconds
    output_file = recorder.record(5, "sample_audio.wav")
    print(f"✓ Audio saved to {output_file}")
    
    # Show next steps
    print("\n" + "="*60)
    print("Next steps:")
    print("1. Run 'python examples.py' to transcribe this audio")
    print("="*60 + "\n")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        quick_record_example()
    else:
        interactive_recording()
