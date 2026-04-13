"""
Audio Processing utilities for speech recognition
Handles audio format conversion, preprocessing, and analysis
"""

import os

# Add Homebrew to PATH for ffmpeg
homebrew_paths = ["/opt/homebrew/bin", "/opt/homebrew/sbin", "/usr/local/bin"]
current_path = os.environ.get('PATH', '')
for path in homebrew_paths:
    if path not in current_path:
        os.environ['PATH'] = f"{path}:{current_path}"

import librosa
import soundfile as sf
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class AudioProcessor:
    """Audio processing and analysis utilities"""

    @staticmethod
    def load_audio(audio_path, sr=16000):
        """
        Load audio file with librosa
        
        Args:
            audio_path (str): Path to audio file
            sr (int): Sample rate (default 16kHz, standard for speech)
            
        Returns:
            tuple: (audio_data, sample_rate)
        """
        try:
            audio, sr = librosa.load(audio_path, sr=sr)
            logger.info(f"Loaded audio: {Path(audio_path).name} | Duration: {len(audio)/sr:.2f}s")
            return audio, sr
        except Exception as e:
            logger.error(f"Failed to load audio: {str(e)}")
            raise

    @staticmethod
    def save_audio(audio, output_path, sr=16000):
        """
        Save audio to file
        
        Args:
            audio (np.array): Audio data
            output_path (str): Output file path
            sr (int): Sample rate
        """
        try:
            sf.write(output_path, audio, sr)
            logger.info(f"Audio saved to {output_path}")
        except Exception as e:
            logger.error(f"Failed to save audio: {str(e)}")
            raise

    @staticmethod
    def convert_audio_format(input_path, output_path, sr=16000):
        """
        Convert audio between formats
        
        Args:
            input_path (str): Input audio file
            output_path (str): Output audio file
            sr (int): Target sample rate
        """
        audio, sr = AudioProcessor.load_audio(input_path, sr=sr)
        AudioProcessor.save_audio(audio, output_path, sr=sr)
        logger.info(f"Converted {input_path} to {output_path}")

    @staticmethod
    def resample_audio(audio, orig_sr, target_sr):
        """
        Resample audio to different sample rate
        
        Args:
            audio (np.array): Audio data
            orig_sr (int): Original sample rate
            target_sr (int): Target sample rate
            
        Returns:
            np.array: Resampled audio
        """
        if orig_sr == target_sr:
            return audio
        
        resampled = librosa.resample(audio, orig_sr=orig_sr, target_sr=target_sr)
        logger.info(f"Resampled from {orig_sr}Hz to {target_sr}Hz")
        return resampled

    @staticmethod
    def trim_silence(audio, sr, top_db=30):
        """
        Trim silence from audio
        
        Args:
            audio (np.array): Audio data
            sr (int): Sample rate
            top_db (int): Threshold for silence detection
            
        Returns:
            np.array: Trimmed audio
        """
        trimmed, _ = librosa.effects.trim(audio, top_db=top_db)
        logger.info(f"Trimmed silence: {len(audio)/sr:.2f}s -> {len(trimmed)/sr:.2f}s")
        return trimmed

    @staticmethod
    def normalize_audio(audio):
        """
        Normalize audio to [-1, 1] range
        
        Args:
            audio (np.array): Audio data
            
        Returns:
            np.array: Normalized audio
        """
        return audio / np.max(np.abs(audio))

    @staticmethod
    def extract_features(audio, sr):
        """
        Extract important audio features
        
        Args:
            audio (np.array): Audio data
            sr (int): Sample rate
            
        Returns:
            dict: Dictionary with various audio features
        """
        mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13)
        spectral_centroid = librosa.feature.spectral_centroid(y=audio, sr=sr)
        zero_crossing_rate = librosa.feature.zero_crossing_rate(audio)
        
        features = {
            "duration": len(audio) / sr,
            "rms_energy": float(np.sqrt(np.mean(audio ** 2))),
            "mfcc_mean": float(np.mean(mfcc)),
            "spectral_centroid_mean": float(np.mean(spectral_centroid)),
            "zero_crossing_rate_mean": float(np.mean(zero_crossing_rate))
        }
        
        return features

    @staticmethod
    def plot_waveform(audio, sr, title="Waveform"):
        """
        Plot audio waveform
        
        Args:
            audio (np.array): Audio data
            sr (int): Sample rate
            title (str): Plot title
        """
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(12, 4))
        librosa.display.waveshow(audio, sr=sr, ax=ax)
        ax.set_title(title)
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Amplitude')
        plt.tight_layout()
        return fig

    @staticmethod
    def plot_spectrogram(audio, sr, title="Spectrogram"):
        """
        Plot audio spectrogram
        
        Args:
            audio (np.array): Audio data
            sr (int): Sample rate
            title (str): Plot title
        """
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(12, 4))
        D = librosa.power_to_db(np.abs(librosa.stft(audio)) ** 2, ref=np.max)
        img = librosa.display.specshow(D, sr=sr, x_axis='time', y_axis='log', ax=ax)
        plt.colorbar(img, ax=ax, format='%+2.0f dB')
        ax.set_title(title)
        plt.tight_layout()
        return fig

    @staticmethod
    def split_audio(audio, sr, segment_duration=30):
        """
        Split audio into segments
        
        Args:
            audio (np.array): Audio data
            sr (int): Sample rate
            segment_duration (int): Segment duration in seconds
            
        Returns:
            list: List of audio segments
        """
        segment_samples = sr * segment_duration
        segments = [
            audio[i:i + segment_samples]
            for i in range(0, len(audio), segment_samples)
        ]
        logger.info(f"Split audio into {len(segments)} segments")
        return segments


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    print("Audio Processor module loaded")
