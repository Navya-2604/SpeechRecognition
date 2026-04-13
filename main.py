"""
Speech Recognition - Main CLI Interface
Complete command-line interface for speech recognition operations
"""

import os
import argparse
import sys
from pathlib import Path

# Add Homebrew to PATH for ffmpeg
homebrew_paths = ["/opt/homebrew/bin", "/opt/homebrew/sbin", "/usr/local/bin"]
current_path = os.environ.get('PATH', '')
for path in homebrew_paths:
    if path not in current_path:
        os.environ['PATH'] = f"{path}:{current_path}"

from speech_recognition_engine import SpeechRecognitionEngine
from audio_processor import AudioProcessor
import json


class SpeechRecognitionCLI:
    """Command-line interface for speech recognition"""

    def __init__(self):
        self.engine = None

    def load_engine(self, model_size="base"):
        """Load the speech recognition engine"""
        if self.engine is None or self.engine.model_size != model_size:
            print(f"Loading model: {model_size}...")
            self.engine = SpeechRecognitionEngine(model_size=model_size)
            print("✓ Model loaded\n")

    def transcribe_file(self, audio_path, model_size="base", language=None, output_format="txt"):
        """Transcribe a single audio file"""
        self.load_engine(model_size)

        try:
            print(f"📄 Transcribing: {audio_path}")
            result = self.engine.transcribe(audio_path, language=language)

            # Get full language name
            lang_code = result['language'].lower()
            language_names = self.engine.get_supported_languages()
            lang_name = language_names.get(lang_code, result['language']).title()

            # Display results
            print(f"\n✓ Transcription Complete!")
            print(f"🌍 Language: {lang_name} ({lang_code.upper()})\n")
            print("="*60)
            print(result['text'])
            print("="*60)

            # Save output
            output_file = self._save_output(audio_path, result, output_format)
            print(f"\n💾 Saved to: {output_file}")

        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return 1

        return 0

    def batch_transcribe(self, audio_dir, model_size="base", language=None, output_format="json"):
        """Transcribe multiple audio files"""
        self.load_engine(model_size)

        try:
            print(f"📁 Processing directory: {audio_dir}\n")
            results = self.engine.batch_transcribe(audio_dir, language=language)

            # Display results
            print("\n" + "="*60)
            print("BATCH TRANSCRIPTION RESULTS")
            print("="*60 + "\n")

            for filename, transcription in results.items():
                status = "✓" if not transcription.startswith("Error") else "✗"
                print(f"{status} {filename}")
                print(f"  {transcription[:100]}...\n")

            # Save batch results
            output_file = self._save_batch_output(audio_dir, results, output_format)
            print(f"💾 Results saved to: {output_file}")

        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return 1

        return 0

    def translate_file(self, audio_path, model_size="base"):
        """Translate audio to English"""
        self.load_engine(model_size)

        try:
            print(f"🌍 Transcribing and Translating: {audio_path}\n")
            result = self.engine.translate(audio_path)

            # Get full language name
            lang_code = result['language'].lower()
            language_names = self.engine.get_supported_languages()
            lang_name = language_names.get(lang_code, result['language']).title()

            print(f"✓ Translation Complete!")
            print(f"Original Language: {lang_name} ({lang_code.upper()})")
            print(f"Translated to: English\n")
            print("="*60)
            print(result['text'])
            print("="*60)

            # Save output
            output_file = self._save_output(audio_path, result, "txt", suffix="_translated")
            print(f"\n💾 Saved to: {output_file}")

        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return 1

        return 0

    def analyze_audio(self, audio_path):
        """Analyze audio file"""
        try:
            print(f"🔍 Analyzing: {audio_path}\n")

            audio, sr = AudioProcessor.load_audio(audio_path)
            features = AudioProcessor.extract_features(audio, sr)

            print("="*60)
            print("AUDIO FEATURES")
            print("="*60)
            for feature_name, value in features.items():
                print(f"{feature_name:<30}: {value:.6f}")
            print("="*60)

        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return 1

        return 0

    def list_languages(self):
        """List supported languages"""
        self.load_engine()
        
        languages = self.engine.get_supported_languages()
        
        print("\n" + "="*60)
        print("SUPPORTED LANGUAGES")
        print("="*60 + "\n")
        
        for code, name in sorted(languages.items()):
            print(f"{code:<5} : {name}")
        
        print("\n" + "="*60)
        print(f"Total: {len(languages)} languages")
        print("="*60 + "\n")

    @staticmethod
    def _save_output(audio_path, result, output_format="txt", suffix=""):
        """Save transcription to file"""
        base_path = Path(audio_path).stem + suffix
        
        if output_format == "json":
            output_file = f"{base_path}.json"
            with open(output_file, 'w') as f:
                json.dump(result, f, indent=2)
        
        elif output_format == "vtt":
            output_file = f"{base_path}.vtt"
            with open(output_file, 'w') as f:
                f.write("WEBVTT\n\n")
                for seg in result.get('segments', []):
                    start = SpeechRecognitionCLI._format_timestamp(seg['start'])
                    end = SpeechRecognitionCLI._format_timestamp(seg['end'])
                    f.write(f"{start} --> {end}\n{seg['text']}\n\n")
        
        elif output_format == "srt":
            output_file = f"{base_path}.srt"
            with open(output_file, 'w') as f:
                for idx, seg in enumerate(result.get('segments', []), 1):
                    start = SpeechRecognitionCLI._format_srt_timestamp(seg['start'])
                    end = SpeechRecognitionCLI._format_srt_timestamp(seg['end'])
                    f.write(f"{idx}\n{start} --> {end}\n{seg['text']}\n\n")
        
        else:  # txt format
            output_file = f"{base_path}.txt"
            with open(output_file, 'w') as f:
                f.write(result['text'])
        
        return output_file

    @staticmethod
    def _save_batch_output(audio_dir, results, output_format="json"):
        """Save batch results"""
        output_file = f"batch_transcription_results.{output_format}"
        
        if output_format == "json":
            with open(output_file, 'w') as f:
                json.dump(results, f, indent=2)
        else:
            with open(output_file, 'w') as f:
                for filename, text in results.items():
                    f.write(f"{'='*60}\n{filename}\n{'='*60}\n")
                    f.write(f"{text}\n\n")
        
        return output_file

    @staticmethod
    def _format_timestamp(seconds):
        """Format timestamp for VTT"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millis:03d}"

    @staticmethod
    def _format_srt_timestamp(seconds):
        """Format timestamp for SRT"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="🎤 Speech Recognition - Convert audio to text using AI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Transcribe a single file
  python main.py transcribe audio.mp3
  
  # Transcribe with specific language
  python main.py transcribe audio.wav -l es
  
  # Batch transcribe directory
  python main.py batch-transcribe ./audio_samples/
  
  # Translate audio to English
  python main.py translate audio_spanish.mp3
  
  # Analyze audio features
  python main.py analyze audio.wav
  
  # List supported languages
  python main.py languages
  
  # Use large model for better accuracy
  python main.py transcribe audio.mp3 -m large
        """
    )

    parser.add_argument(
        "command",
        choices=["transcribe", "batch-transcribe", "translate", "analyze", "languages"],
        help="Command to execute"
    )

    parser.add_argument(
        "input",
        nargs="?",
        help="Audio file or directory path"
    )

    parser.add_argument(
        "-m", "--model",
        choices=["tiny", "base", "small", "medium", "large"],
        default="base",
        help="Model size (default: base)"
    )

    parser.add_argument(
        "-l", "--language",
        help="Language code (e.g., en, es, fr). Auto-detected if not specified"
    )

    parser.add_argument(
        "-o", "--output",
        choices=["txt", "json", "vtt", "srt"],
        default="txt",
        help="Output format (default: txt)"
    )

    args = parser.parse_args()

    cli = SpeechRecognitionCLI()

    # Execute command
    if args.command == "transcribe":
        if not args.input:
            parser.error("audio file required for transcribe command")
        return cli.transcribe_file(args.input, args.model, args.language, args.output)

    elif args.command == "batch-transcribe":
        if not args.input:
            parser.error("directory required for batch-transcribe command")
        return cli.batch_transcribe(args.input, args.model, args.language, args.output)

    elif args.command == "translate":
        if not args.input:
            parser.error("audio file required for translate command")
        return cli.translate_file(args.input, args.model)

    elif args.command == "analyze":
        if not args.input:
            parser.error("audio file required for analyze command")
        return cli.analyze_audio(args.input)

    elif args.command == "languages":
        cli.list_languages()
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
