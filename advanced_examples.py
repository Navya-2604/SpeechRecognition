"""
Advanced Examples for Speech Recognition
Demonstrates advanced features and use cases
"""

import os
from speech_recognition_engine import SpeechRecognitionEngine
from audio_processor import AudioProcessor
import json


class AdvancedExamples:
    """Advanced speech recognition examples"""

    @staticmethod
    def example_multilingual_comparison():
        """Compare transcription in multiple languages"""
        print("\n" + "="*60)
        print("EXAMPLE: Multilingual Comparison")
        print("="*60)
        
        engine = SpeechRecognitionEngine(model_size="base")
        
        # Assume you have a multilingual audio file
        audio_file = "multilingual_audio.wav"
        
        if not os.path.exists(audio_file):
            print(f"\n⚠️  {audio_file} not found.")
            print("Create a multilingual audio file to test this example.")
            return
        
        languages_to_test = ['en', 'es', 'fr', 'de', 'zh']
        results = {}
        
        print(f"\nTranscribing with different language assumptions:\n")
        
        for lang in languages_to_test:
            try:
                result = engine.transcribe(audio_file, language=lang)
                results[lang] = result['text']
                print(f"[{lang.upper()}] {result['text'][:80]}...")
            except Exception as e:
                print(f"[{lang.upper()}] Error: {str(e)}")
        
        print("\n" + "="*60)

    @staticmethod
    def example_quality_analysis():
        """Analyze audio quality before transcription"""
        print("\n" + "="*60)
        print("EXAMPLE: Audio Quality Analysis")
        print("="*60)
        
        audio_file = "sample_audio.wav"
        
        if not os.path.exists(audio_file):
            print(f"\n⚠️  {audio_file} not found.")
            return
        
        # Load and analyze
        audio, sr = AudioProcessor.load_audio(audio_file)
        
        # Quality metrics
        rms = np.sqrt(np.mean(audio ** 2))
        peak = np.max(np.abs(audio))
        noise_floor = np.percentile(np.abs(audio), 10)
        snr = 20 * np.log10(peak / noise_floor) if noise_floor > 0 else 0
        
        print(f"\nAudio Quality Metrics:")
        print("-" * 60)
        print(f"Sample Rate: {sr} Hz")
        print(f"Duration: {len(audio)/sr:.2f} seconds")
        print(f"RMS Level: {rms:.4f}")
        print(f"Peak Level: {peak:.4f}")
        print(f"Estimated SNR: {snr:.2f} dB")
        
        # Quality assessment
        print(f"\nQuality Assessment:")
        if snr > 20:
            print("✓ Audio quality: EXCELLENT")
        elif snr > 10:
            print("✓ Audio quality: GOOD")
        elif snr > 5:
            print("⚠️  Audio quality: FAIR (may have background noise)")
        else:
            print("❌ Audio quality: POOR (high noise levels)")
        
        print("-" * 60)

    @staticmethod
    def example_batch_with_quality_check():
        """Batch process with quality filtering"""
        print("\n" + "="*60)
        print("EXAMPLE: Batch Processing with Quality Check")
        print("="*60)
        
        engine = SpeechRecognitionEngine(model_size="base")
        audio_dir = "audio_samples"
        
        if not os.path.exists(audio_dir):
            print(f"\n⚠️  Directory '{audio_dir}' not found.")
            return
        
        # Quality threshold
        MIN_DURATION = 1.0
        MAX_DURATION = 300.0
        
        results = []
        
        for audio_file in os.listdir(audio_dir):
            if not audio_file.endswith(('.mp3', '.wav', '.m4a', '.flac', '.ogg')):
                continue
            
            audio_path = os.path.join(audio_dir, audio_file)
            
            # Check quality
            try:
                audio, sr = AudioProcessor.load_audio(audio_path)
                duration = len(audio) / sr
                
                if duration < MIN_DURATION:
                    print(f"⏭️  {audio_file} - too short ({duration:.2f}s)")
                    continue
                
                if duration > MAX_DURATION:
                    print(f"⏭️  {audio_file} - too long ({duration:.2f}s)")
                    continue
                
                # Transcribe
                result = engine.transcribe(audio_path)
                results.append({
                    'file': audio_file,
                    'duration': duration,
                    'language': result['language'],
                    'text': result['text']
                })
                
                print(f"✓ {audio_file} ({duration:.2f}s) - {result['language'].upper()}")
            
            except Exception as e:
                print(f"✗ {audio_file} - {str(e)}")
        
        # Save results
        output_file = "batch_results_filtered.json"
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        
        print(f"\n✓ Processed {len(results)} files")
        print(f"Results saved to: {output_file}")
        print("="*60)

    @staticmethod
    def example_confidence_based_filtering():
        """Process segments based on confidence"""
        print("\n" + "="*60)
        print("EXAMPLE: Confidence-Based Segment Filtering")
        print("="*60)
        
        engine = SpeechRecognitionEngine(model_size="base")
        audio_file = "sample_audio.wav"
        
        if not os.path.exists(audio_file):
            print(f"\n⚠️  {audio_file} not found.")
            return
        
        result = engine.transcribe_with_confidence(audio_file)
        
        # Filter high-confidence segments
        high_confidence = [s for s in result['segments'] if s.get('confidence', 0) > 0.8]
        medium_confidence = [s for s in result['segments'] if 0.5 < s.get('confidence', 0) <= 0.8]
        low_confidence = [s for s in result['segments'] if s.get('confidence', 0) <= 0.5]
        
        print(f"\nSegment Confidence Analysis:")
        print("-" * 60)
        print(f"Total segments: {len(result['segments'])}")
        print(f"High confidence (>0.8): {len(high_confidence)}")
        print(f"Medium confidence (0.5-0.8): {len(medium_confidence)}")
        print(f"Low confidence (<0.5): {len(low_confidence)}")
        
        if high_confidence:
            print(f"\nHigh Confidence Segments:")
            for seg in high_confidence[:3]:  # Show first 3
                print(f"  [{seg['start']:.2f}s] {seg['text']}")
        
        print("-" * 60)

    @staticmethod
    def example_custom_preprocessing():
        """Apply custom audio preprocessing"""
        print("\n" + "="*60)
        print("EXAMPLE: Custom Audio Preprocessing")
        print("="*60)
        
        audio_file = "sample_audio.wav"
        
        if not os.path.exists(audio_file):
            print(f"\n⚠️  {audio_file} not found.")
            return
        
        # Original
        audio, sr = AudioProcessor.load_audio(audio_file)
        original_length = len(audio)
        
        # Preprocessing pipeline
        print(f"\nOriginal audio: {original_length/sr:.2f}s\n")
        
        # Step 1: Trim silence
        audio = AudioProcessor.trim_silence(audio, sr, top_db=30)
        print(f"✓ After silence trimming: {len(audio)/sr:.2f}s")
        
        # Step 2: Normalize
        audio = AudioProcessor.normalize_audio(audio)
        print(f"✓ After normalization: Range [{np.min(audio):.4f}, {np.max(np.abs(audio)):.4f}]")
        
        # Step 3: Resample if needed
        target_sr = 16000
        if sr != target_sr:
            audio = AudioProcessor.resample_audio(audio, sr, target_sr)
            print(f"✓ After resampling: {sr}Hz -> {target_sr}Hz")
        
        # Save preprocessed
        output_file = "preprocessed_audio.wav"
        AudioProcessor.save_audio(audio, output_file, sr)
        
        print(f"\n✓ Preprocessed audio saved to: {output_file}")
        print(f"Reduction: {original_length/sr:.2f}s -> {len(audio)/sr:.2f}s")
        print("="*60)

    @staticmethod
    def example_language_detection():
        """Demonstrate language detection"""
        print("\n" + "="*60)
        print("EXAMPLE: Language Detection")
        print("="*60)
        
        engine = SpeechRecognitionEngine(model_size="base")
        
        # Multiple audio files for testing
        test_files = [
            ("english_audio.wav", "en"),
            ("spanish_audio.wav", "es"),
            ("french_audio.wav", "fr"),
        ]
        
        print("\nLanguage Detection Results:")
        print("-" * 60)
        
        for audio_file, expected_lang in test_files:
            if not os.path.exists(audio_file):
                print(f"⏭️  {audio_file} not found - skipping")
                continue
            
            try:
                result = engine.transcribe(audio_file)
                detected_lang = result['language'].upper()
                expected_lang_display = expected_lang.upper()
                
                status = "✓" if detected_lang == expected_lang_display else "⚠️"
                print(f"{status} {audio_file}")
                print(f"   Expected: {expected_lang_display} | Detected: {detected_lang}")
            
            except Exception as e:
                print(f"✗ {audio_file}: {str(e)}")
        
        print("-" * 60)

    @staticmethod
    def example_segment_analysis():
        """Detailed segment analysis"""
        print("\n" + "="*60)
        print("EXAMPLE: Detailed Segment Analysis")
        print("="*60)
        
        engine = SpeechRecognitionEngine(model_size="base")
        audio_file = "sample_audio.wav"
        
        if not os.path.exists(audio_file):
            print(f"\n⚠️  {audio_file} not found.")
            return
        
        result = engine.transcribe(audio_file)
        
        # Analysis
        segments = result['segments']
        print(f"\nTranscription Analysis:")
        print("-" * 60)
        print(f"Total segments: {len(segments)}")
        print(f"Total duration: {segments[-1]['end']:.2f}s")
        
        # Calculate segment statistics
        segment_lengths = [s['end'] - s['start'] for s in segments]
        segment_words = [len(s['text'].split()) for s in segments]
        
        print(f"\nSegment Duration Stats:")
        print(f"  Average: {sum(segment_lengths)/len(segment_lengths):.2f}s")
        print(f"  Min: {min(segment_lengths):.2f}s")
        print(f"  Max: {max(segment_lengths):.2f}s")
        
        print(f"\nWord Count Stats:")
        print(f"  Average: {sum(segment_words)/len(segment_words):.1f} words")
        print(f"  Total: {sum(segment_words)} words")
        
        # Top 3 longest segments
        top_segments = sorted(segments, key=lambda x: x['end']-x['start'], reverse=True)[:3]
        print(f"\nLongest Segments:")
        for i, seg in enumerate(top_segments, 1):
            duration = seg['end'] - seg['start']
            print(f"  {i}. [{seg['start']:.2f}s - {seg['end']:.2f}s] ({duration:.2f}s)")
            print(f"     {seg['text'][:60]}...")
        
        print("-" * 60)


def run_all_examples():
    """Run all advanced examples"""
    print("\n" + "🎤 ADVANCED SPEECH RECOGNITION EXAMPLES 🎤".center(60))
    print("="*60)
    
    examples = AdvancedExamples()
    
    # Note: Import numpy for use in examples
    try:
        import numpy as np
        globals()['np'] = np
    except ImportError:
        pass
    
    examples.example_quality_analysis()
    examples.example_batch_with_quality_check()
    examples.example_language_detection()
    examples.example_segment_analysis()
    examples.example_custom_preprocessing()
    examples.example_multilingual_comparison()
    examples.example_confidence_based_filtering()
    
    print("\n" + "="*60)
    print("Advanced examples completed!")
    print("="*60 + "\n")


if __name__ == "__main__":
    import numpy
    import sys
    
    # Make numpy available to the module
    globals()['np'] = numpy
    
    if len(sys.argv) > 1:
        # Run specific example
        example_name = sys.argv[1]
        examples = AdvancedExamples()
        
        if hasattr(examples, f"example_{example_name}"):
            getattr(examples, f"example_{example_name}")()
        else:
            print(f"Unknown example: {example_name}")
    else:
        run_all_examples()
