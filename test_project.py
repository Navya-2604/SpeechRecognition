"""
Unit Tests for Speech Recognition Project
Tests for core components
"""

import unittest
import tempfile
import numpy as np
from pathlib import Path
import soundfile as sf
from speech_recognition_engine import SpeechRecognitionEngine
from audio_processor import AudioProcessor


class TestAudioProcessor(unittest.TestCase):
    """Tests for AudioProcessor"""

    def setUp(self):
        """Create temporary test audio file"""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.sr = 16000
        
        # Create a simple sine wave
        duration = 2
        t = np.linspace(0, duration, int(self.sr * duration))
        frequency = 440  # Hz
        self.audio = np.sin(2 * np.pi * frequency * t).astype(np.float32)
        
        # Save test audio
        self.test_audio_path = Path(self.temp_dir.name) / "test_audio.wav"
        sf.write(self.test_audio_path, self.audio, self.sr)

    def tearDown(self):
        """Clean up temporary files"""
        self.temp_dir.cleanup()

    def test_load_audio(self):
        """Test audio loading"""
        audio, sr = AudioProcessor.load_audio(str(self.test_audio_path))
        self.assertEqual(sr, self.sr)
        self.assertGreater(len(audio), 0)

    def test_save_audio(self):
        """Test audio saving"""
        output_path = Path(self.temp_dir.name) / "output.wav"
        AudioProcessor.save_audio(self.audio, str(output_path), self.sr)
        self.assertTrue(output_path.exists())

    def test_normalize_audio(self):
        """Test audio normalization"""
        normalized = AudioProcessor.normalize_audio(self.audio)
        self.assertLessEqual(np.max(np.abs(normalized)), 1.0)

    def test_resample_audio(self):
        """Test audio resampling"""
        target_sr = 8000
        resampled = AudioProcessor.resample_audio(self.audio, self.sr, target_sr)
        expected_length = int(len(self.audio) * target_sr / self.sr)
        self.assertAlmostEqual(len(resampled), expected_length, delta=1)

    def test_trim_silence(self):
        """Test silence trimming"""
        # Audio with silence at start and end
        silence = np.zeros(self.sr // 2)
        audio_with_silence = np.concatenate([silence, self.audio, silence])
        
        trimmed = AudioProcessor.trim_silence(audio_with_silence, self.sr)
        self.assertGreater(len(audio_with_silence), len(trimmed))

    def test_extract_features(self):
        """Test feature extraction"""
        features = AudioProcessor.extract_features(self.audio, self.sr)
        
        self.assertIn('duration', features)
        self.assertIn('rms_energy', features)
        self.assertIn('mfcc_mean', features)
        self.assertIn('spectral_centroid_mean', features)
        self.assertIn('zero_crossing_rate_mean', features)
        
        # Verify values are reasonable
        self.assertGreater(features['duration'], 1.0)
        self.assertGreaterEqual(features['rms_energy'], 0)


class TestSpeechRecognitionEngine(unittest.TestCase):
    """Tests for SpeechRecognitionEngine"""

    def setUp(self):
        """Initialize engine"""
        # Note: This will download the model on first run
        self.engine = SpeechRecognitionEngine(model_size="tiny")

    def test_model_loading(self):
        """Test model loads correctly"""
        self.assertIsNotNone(self.engine.model)
        self.assertEqual(self.engine.model_size, "tiny")

    def test_get_supported_languages(self):
        """Test language support"""
        languages = self.engine.get_supported_languages()
        self.assertGreater(len(languages), 50)
        self.assertIn('en', languages)
        self.assertIn('es', languages)

    def test_language_names(self):
        """Test language names"""
        languages = self.engine.get_supported_languages()
        self.assertEqual(languages['en'], 'English')
        self.assertEqual(languages['es'], 'Spanish')

    def test_model_size_attribute(self):
        """Test model size is stored correctly"""
        self.assertEqual(self.engine.model_size, "tiny")


class TestIntegration(unittest.TestCase):
    """Integration tests"""

    def setUp(self):
        """Setup for integration tests"""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.sr = 16000

    def tearDown(self):
        """Cleanup"""
        self.temp_dir.cleanup()

    def test_audio_processing_pipeline(self):
        """Test complete audio processing pipeline"""
        # Create test audio
        duration = 2
        t = np.linspace(0, duration, int(self.sr * duration))
        audio = np.sin(2 * np.pi * 440 * t).astype(np.float32)
        
        # Process
        audio = AudioProcessor.normalize_audio(audio)
        audio = AudioProcessor.trim_silence(audio, self.sr)
        
        # Verify
        self.assertLessEqual(np.max(np.abs(audio)), 1.0)
        self.assertGreater(len(audio), 0)

    def test_save_and_load_roundtrip(self):
        """Test save and load consistency"""
        duration = 1
        t = np.linspace(0, duration, int(self.sr * duration))
        audio_original = np.sin(2 * np.pi * 440 * t).astype(np.float32)
        
        # Save
        test_path = Path(self.temp_dir.name) / "roundtrip.wav"
        AudioProcessor.save_audio(audio_original, str(test_path), self.sr)
        
        # Load
        audio_loaded, sr_loaded = AudioProcessor.load_audio(str(test_path))
        
        # Verify
        self.assertEqual(sr_loaded, self.sr)
        np.testing.assert_array_almost_equal(audio_original, audio_loaded, decimal=5)


def run_tests():
    """Run all tests"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestAudioProcessor))
    suite.addTests(loader.loadTestsFromTestCase(TestSpeechRecognitionEngine))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    import sys
    sys.exit(run_tests())
