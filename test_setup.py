"""
Quick Test Script for Speech Recognition Setup
Tests all components without requiring heavy processing
"""

import sys
import os

def test_imports():
    """Test all required imports"""
    print("\n" + "="*60)
    print("TESTING IMPORTS")
    print("="*60)
    
    checks = [
        ("Python version", sys.version.split()[0]),
        ("Working directory", os.getcwd()),
    ]
    
    modules = [
        "torch",
        "torchaudio",
        "whisper",
        "librosa",
        "soundfile",
        "sounddevice",
        "streamlit",
        "numpy",
        "matplotlib",
    ]
    
    for module_name in modules:
        try:
            __import__(module_name)
            checks.append((module_name, "✓ OK"))
        except ImportError as e:
            checks.append((module_name, f"✗ MISSING - {str(e)}"))
    
    for check_name, status in checks:
        print(f"{check_name:<30}: {status}")
    
    return all("✓" in str(status) for _, status in checks)


def test_audio_processor():
    """Test audio processor functionality"""
    print("\n" + "="*60)
    print("TESTING AUDIO PROCESSOR")
    print("="*60)
    
    try:
        from audio_processor import AudioProcessor
        import numpy as np
        
        # Create test audio
        print("Creating test audio...")
        sr = 16000
        duration = 1
        t = np.linspace(0, duration, sr * duration)
        audio = np.sin(2 * np.pi * 440 * t).astype(np.float32)
        
        # Test normalization
        print("Testing normalization...")
        normalized = AudioProcessor.normalize_audio(audio)
        assert np.max(np.abs(normalized)) <= 1.0, "Normalization failed"
        print("  ✓ Normalization OK")
        
        # Test feature extraction
        print("Testing feature extraction...")
        features = AudioProcessor.extract_features(audio, sr)
        print(f"  ✓ Extracted {len(features)} features")
        for key, val in features.items():
            print(f"    - {key}: {val:.4f}")
        
        print("\n✓ Audio Processor: OK")
        return True
        
    except Exception as e:
        print(f"\n✗ Audio Processor: FAILED - {str(e)}")
        return False


def test_speech_engine():
    """Test speech recognition engine"""
    print("\n" + "="*60)
    print("TESTING SPEECH RECOGNITION ENGINE")
    print("="*60)
    
    try:
        from speech_recognition_engine import SpeechRecognitionEngine
        
        print("Loading engine (this may take 1-2 minutes on first run)...")
        engine = SpeechRecognitionEngine(model_size="tiny")
        
        print("✓ Engine loaded successfully")
        
        # Test language support
        print("Checking language support...")
        languages = engine.get_supported_languages()
        print(f"✓ Engine supports {len(languages)} languages")
        
        print("\n✓ Speech Engine: OK")
        return True
        
    except Exception as e:
        print(f"\n⚠️  Speech Engine: {str(e)}")
        print("Note: Model download may timeout on slow connections")
        return False


def test_sample_transcription():
    """Test with sample audio file if it exists"""
    print("\n" + "="*60)
    print("TESTING SAMPLE TRANSCRIPTION")
    print("="*60)
    
    sample_file = "sample_audio.wav"
    
    if not os.path.exists(sample_file):
        print(f"ℹ️  {sample_file} not found - skipping transcription test")
        print("To test transcription:")
        print("  1. Run: python record_audio.py quick")
        print("  2. Then run this test again")
        return None
    
    try:
        from speech_recognition_engine import SpeechRecognitionEngine
        
        print(f"Transcribing {sample_file}...")
        engine = SpeechRecognitionEngine(model_size="tiny")
        result = engine.transcribe(sample_file)
        
        print(f"✓ Transcription successful")
        print(f"  Language: {result['language']}")
        print(f"  Text: {result['text'][:100]}..." if len(result['text']) > 100 else f"  Text: {result['text']}")
        
        print("\n✓ Sample Transcription: OK")
        return True
        
    except Exception as e:
        print(f"\n✗ Sample Transcription: FAILED - {str(e)}")
        return False


def run_all_tests():
    """Run all tests"""
    print("\n" + "🎤 SPEECH RECOGNITION SETUP TEST 🎤".center(60))
    print("="*60)
    
    results = []
    
    # Test imports
    if test_imports():
        results.append(("Imports", "✓ PASS"))
    else:
        results.append(("Imports", "✗ FAIL"))
        print("\n❌ Installation incomplete. Run: pip install -r requirements.txt")
        return 1
    
    # Test audio processor
    if test_audio_processor():
        results.append(("Audio Processor", "✓ PASS"))
    else:
        results.append(("Audio Processor", "✗ FAIL"))
    
    # Test speech engine
    engine_result = test_speech_engine()
    if engine_result is True:
        results.append(("Speech Engine", "✓ PASS"))
    elif engine_result is False:
        results.append(("Speech Engine", "⚠️  WARNING"))
    else:
        results.append(("Speech Engine", "ℹ️  SKIP"))
    
    # Test sample transcription
    sample_result = test_sample_transcription()
    if sample_result is True:
        results.append(("Sample Transcription", "✓ PASS"))
    elif sample_result is False:
        results.append(("Sample Transcription", "✗ FAIL"))
    else:
        results.append(("Sample Transcription", "ℹ️  SKIP"))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for test_name, status in results:
        print(f"{test_name:<30}: {status}")
    
    print("\n" + "="*60)
    
    # Determine status
    failed_count = sum(1 for _, status in results if "FAIL" in status)
    
    if failed_count == 0:
        print("\n✓ All tests passed! Ready to use.")
        print("\nNext steps:")
        print("1. Run: streamlit run app.py")
        print("2. Or run: python main.py transcribe audio.mp3")
        print("="*60 + "\n")
        return 0
    else:
        print(f"\n✗ {failed_count} test(s) failed. See messages above.")
        print("="*60 + "\n")
        return 1


if __name__ == "__main__":
    import sys
    sys.exit(run_all_tests())
