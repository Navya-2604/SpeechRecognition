"""
Speech Recognition Engine using OpenAI Whisper
This module provides functionality to transcribe audio files to text using state-of-the-art models.
"""

import os

# Add Homebrew to PATH for ffmpeg (must be before any imports that need ffmpeg)
homebrew_paths = ["/opt/homebrew/bin", "/opt/homebrew/sbin", "/usr/local/bin"]
current_path = os.environ.get('PATH', '')
for path in homebrew_paths:
    if path not in current_path:
        os.environ['PATH'] = f"{path}:{current_path}"

import whisper
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SpeechRecognitionEngine:
    """
    Speech recognition engine using OpenAI's Whisper model
    Supports multiple languages and various audio formats
    """

    def __init__(self, model_size="base"):
        """
        Initialize the speech recognition engine
        
        Args:
            model_size (str): Model size - "tiny", "base", "small", "medium", "large"
                            Larger models are more accurate but slower
        """
        self.model_size = model_size
        logger.info(f"Loading Whisper model: {model_size}")
        self.model = whisper.load_model(model_size)
        logger.info("Model loaded successfully")

    def transcribe(self, audio_path, language=None):
        """
        Transcribe audio file to text
        
        Args:
            audio_path (str): Path to audio file
            language (str): Language code (e.g., "en", "es", "fr"). If None, auto-detect
            
        Returns:
            dict: Contains 'text', 'language', 'segments' with detailed info
        """
        try:
            if not os.path.exists(audio_path):
                raise FileNotFoundError(f"Audio file not found: {audio_path}")
            
            logger.info(f"Transcribing: {audio_path}")
            
            result = self.model.transcribe(
                audio_path,
                language=language,
                verbose=False
            )
            
            logger.info(f"Transcription complete")
            return result
            
        except Exception as e:
            logger.error(f"Transcription failed: {str(e)}")
            raise

    def transcribe_with_confidence(self, audio_path, language=None):
        """
        Transcribe with confidence scores for each segment
        
        Args:
            audio_path (str): Path to audio file
            language (str): Language code
            
        Returns:
            dict: Transcription with confidence scores
        """
        result = self.transcribe(audio_path, language)
        
        # Add confidence information from segments
        confidence_data = {
            "full_text": result["text"],
            "language": result["language"],
            "segments": [
                {
                    "start": seg["start"],
                    "end": seg["end"],
                    "text": seg["text"],
                    "confidence": seg.get("confidence", "N/A")
                }
                for seg in result["segments"]
            ]
        }
        
        return confidence_data

    def batch_transcribe(self, audio_dir, language=None):
        """
        Transcribe multiple audio files in a directory
        
        Args:
            audio_dir (str): Directory containing audio files
            language (str): Language code
            
        Returns:
            dict: Transcription results for all files
        """
        results = {}
        audio_extensions = {".mp3", ".wav", ".m4a", ".flac", ".ogg"}
        
        audio_path = Path(audio_dir)
        audio_files = [f for f in audio_path.iterdir() 
                      if f.suffix.lower() in audio_extensions]
        
        logger.info(f"Found {len(audio_files)} audio files to transcribe")
        
        for audio_file in audio_files:
            try:
                result = self.transcribe(str(audio_file), language)
                results[audio_file.name] = result["text"]
                logger.info(f"✓ {audio_file.name}")
            except Exception as e:
                logger.error(f"✗ {audio_file.name}: {str(e)}")
                results[audio_file.name] = f"Error: {str(e)}"
        
        return results

    def get_supported_languages(self):
        """Get list of supported languages"""
        return whisper.tokenizer.LANGUAGES

    def translate(self, audio_path):
        """
        Transcribe audio and translate to English
        
        Args:
            audio_path (str): Path to audio file
            
        Returns:
            dict: Transcription and translation
        """
        try:
            logger.info(f"Transcribing and translating: {audio_path}")
            result = self.model.transcribe(audio_path, task="translate")
            return result
        except Exception as e:
            logger.error(f"Translation failed: {str(e)}")
            raise


if __name__ == "__main__":
    # Example usage
    engine = SpeechRecognitionEngine(model_size="base")
    
    # Print supported languages
    print("Supported languages (first 10):")
    languages = engine.get_supported_languages()
    for code, name in list(languages.items())[:10]:
        print(f"  {code}: {name}")
