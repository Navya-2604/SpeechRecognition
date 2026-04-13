"""
Example script for basic speech recognition
Demonstrates how to transcribe a single audio file
"""

from speech_recognition_engine import SpeechRecognitionEngine
from audio_processor import AudioProcessor
import os


def example_basic_transcription():
    """Basic transcription example"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Speech Recognition")
    print("="*60)
    
    # Initialize engine with base model
    engine = SpeechRecognitionEngine(model_size="base")
    
    # Check if sample audio exists
    sample_audio = "sample_audio.wav"
    
    if not os.path.exists(sample_audio):
        print(f"\n⚠️  Sample audio ({sample_audio}) not found.")
        print("To use this example:")
        print("1. Record an audio file using record_audio.py")
        print("2. Or place an existing audio file in this directory")
        print("\nSupported formats: .mp3, .wav, .m4a, .flac, .ogg")
        return
    
    # Transcribe the audio
    result = engine.transcribe(sample_audio)
    
    print(f"\n✓ Transcription successful!")
    print(f"Language detected: {result['language']}")
    print(f"\nTranscription text:")
    print("-" * 60)
    print(result['text'])
    print("-" * 60)


def example_confidence_scores():
    """Transcription with confidence scores"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Transcription with Confidence Scores")
    print("="*60)
    
    engine = SpeechRecognitionEngine(model_size="base")
    sample_audio = "sample_audio.wav"
    
    if not os.path.exists(sample_audio):
        print(f"⚠️  {sample_audio} not found.")
        return
    
    result = engine.transcribe_with_confidence(sample_audio)
    
    print(f"\nFull Text: {result['full_text']}")
    print(f"Language: {result['language']}\n")
    print("Segments with Timing:")
    print("-" * 80)
    print(f"{'Start (s)':<10} {'End (s)':<10} {'Text':<40}")
    print("-" * 80)
    
    for seg in result['segments']:
        print(f"{seg['start']:<10.2f} {seg['end']:<10.2f} {seg['text'][:40]}")
    
    print("-" * 80)


def example_batch_transcription():
    """Batch transcription of multiple files"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Batch Transcription")
    print("="*60)
    
    engine = SpeechRecognitionEngine(model_size="base")
    
    # Create sample directory
    sample_dir = "audio_samples"
    if not os.path.exists(sample_dir):
        print(f"⚠️  Directory '{sample_dir}' not found.")
        print("Create this directory and add audio files to use batch transcription.")
        return
    
    results = engine.batch_transcribe(sample_dir)
    
    print(f"\nBatch transcription complete! Results:")
    print("-" * 60)
    
    for filename, transcription in results.items():
        print(f"\n📄 {filename}")
        print(f"   {transcription[:100]}...")


def example_audio_translation():
    """Transcribe and translate audio to English"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Audio Transcription and Translation")
    print("="*60)
    
    engine = SpeechRecognitionEngine(model_size="base")
    sample_audio = "sample_audio.wav"
    
    if not os.path.exists(sample_audio):
        print(f"⚠️  {sample_audio} not found.")
        return
    
    result = engine.translate(sample_audio)
    
    print(f"\nOriginal Language: {result.get('language', 'Unknown')}")
    print(f"Translated to English:")
    print("-" * 60)
    print(result['text'])
    print("-" * 60)


def example_audio_features():
    """Extract and analyze audio features"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Audio Feature Extraction")
    print("="*60)
    
    sample_audio = "sample_audio.wav"
    
    if not os.path.exists(sample_audio):
        print(f"⚠️  {sample_audio} not found.")
        return
    
    # Load and process audio
    audio, sr = AudioProcessor.load_audio(sample_audio)
    
    # Trim silence
    audio_trimmed = AudioProcessor.trim_silence(audio, sr)
    
    # Extract features
    features = AudioProcessor.extract_features(audio_trimmed, sr)
    
    print(f"\nAudio Features:")
    print("-" * 60)
    for feature_name, value in features.items():
        print(f"{feature_name:<30}: {value:.4f}")
    print("-" * 60)


def example_supported_languages():
    """Display supported languages"""
    print("\n" + "="*60)
    print("EXAMPLE 6: Supported Languages")
    print("="*60)
    
    engine = SpeechRecognitionEngine(model_size="base")
    languages = engine.get_supported_languages()
    
    print(f"\nTotal supported languages: {len(languages)}\n")
    print("Sample languages (first 20):")
    print("-" * 60)
    
    for code, name in list(languages.items())[:20]:
        print(f"{code:<5} : {name}")
    
    print("-" * 60)
    print(f"... and {len(languages) - 20} more")


if __name__ == "__main__":
    print("\n" + "🎤 SPEECH RECOGNITION EXAMPLES 🎤".center(60))
    
    # Run examples
    example_basic_transcription()
    example_confidence_scores()
    example_audio_features()
    example_supported_languages()
    example_batch_transcription()
    example_audio_translation()
    
    print("\n" + "="*60)
    print("Examples completed!")
    print("="*60 + "\n")
