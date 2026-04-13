# 🎤 Speech Recognition Project

A complete deep learning-based speech recognition system that transcribes audio files to text using OpenAI's Whisper model. Includes audio processing, analysis tools, and both CLI and web interfaces.

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📋 Features

- **Multi-language Support** - Transcribe audio in 99+ languages
- **High Accuracy** - Uses OpenAI's Whisper model with multiple quality tiers
- **Audio Translation** - Translate foreign languages to English
- **Batch Processing** - Transcribe multiple audio files at once
- **Audio Analysis** - Extract features and visualize waveforms/spectrograms
- **Web Interface** - Interactive Streamlit UI for easy use
- **Audio Recording** - Record directly from microphone
- **Multiple Audio Formats** - MP3, WAV, M4A, FLAC, OGG support

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or navigate to the project directory
cd SpeechRecognition

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Basic Usage

#### Option A: Web Interface (Recommended)
```bash
streamlit run app.py
```
Then open your browser to `http://localhost:8501`

#### Option B: Record Audio & Transcribe
```bash
# Record audio (5 seconds)
python record_audio.py quick

# Transcribe the recording
python examples.py
```

#### Option C: Python Script
```python
from speech_recognition_engine import SpeechRecognitionEngine

# Initialize engine
engine = SpeechRecognitionEngine(model_size="base")

# Transcribe audio
result = engine.transcribe("your_audio.wav")
print(result['text'])
```

---

## 📁 Project Structure

```
SpeechRecognition/
├── speech_recognition_engine.py   # Main speech recognition engine
├── audio_processor.py              # Audio processing utilities
├── record_audio.py                 # Audio recording tool
├── examples.py                     # Example scripts
├── app.py                          # Streamlit web interface
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

---

## 🔧 Core Components

### 1. **SpeechRecognitionEngine** (`speech_recognition_engine.py`)

Main engine for speech recognition using Whisper.

**Key Methods:**
- `transcribe(audio_path, language=None)` - Transcribe single audio file
- `transcribe_with_confidence(audio_path)` - Transcription with segment details
- `batch_transcribe(audio_dir)` - Process multiple files
- `translate(audio_path)` - Transcribe and translate to English
- `get_supported_languages()` - List all supported languages

**Example:**
```python
from speech_recognition_engine import SpeechRecognitionEngine

engine = SpeechRecognitionEngine(model_size="base")
result = engine.transcribe("audio.wav", language="en")
print(result['text'])
```

### 2. **AudioProcessor** (`audio_processor.py`)

Utilities for audio processing and analysis.

**Key Features:**
- Load/save audio files
- Resample to different rates
- Trim silence
- Normalize audio
- Extract audio features (MFCC, spectral centroid, etc.)
- Plot waveforms and spectrograms

**Example:**
```python
from audio_processor import AudioProcessor

# Load audio
audio, sr = AudioProcessor.load_audio("audio.wav")

# Trim silence
audio_clean = AudioProcessor.trim_silence(audio, sr)

# Extract features
features = AudioProcessor.extract_features(audio_clean, sr)
print(f"Duration: {features['duration']:.2f}s")
```

### 3. **AudioRecorder** (`record_audio.py`)

Record audio directly from microphone.

**Features:**
- Fixed duration recording
- Silence detection
- Interactive mode
- Multiple formats

**Example:**
```bash
# Interactive mode
python record_audio.py

# Quick 5-second recording
python record_audio.py quick
```

---

## 📊 Model Sizes & Performance

| Model | Size | Accuracy | Speed | Use Case |
|-------|------|----------|-------|----------|
| **Tiny** | 39M | Fair | ⚡⚡⚡ Fast | Real-time (GPU) |
| **Base** | 74M | Good | ⚡⚡ Balanced | **Recommended** |
| **Small** | 244M | Very Good | ⚡ Slower | High quality |
| **Medium** | 769M | Excellent | Slow | Professional |
| **Large** | 1.5B | Best | Very Slow | Maximum accuracy |

---

## 🌍 Supported Languages

Whisper supports **99+ languages** including:

- **European**: English, Spanish, French, German, Italian, Portuguese, Dutch, Russian, Polish, Czech, Swedish, Norwegian...
- **Asian**: Chinese (Simplified/Traditional), Japanese, Korean, Hindi, Thai, Vietnamese, Indonesian...
- **Middle Eastern**: Arabic, Hebrew, Turkish, Farsi, Urdu...
- **African**: Swahili, Zulu, Hausa...
- And many more!

```python
engine = SpeechRecognitionEngine()
languages = engine.get_supported_languages()
```

---

## 📝 Usage Examples

### Example 1: Basic Transcription
```python
from speech_recognition_engine import SpeechRecognitionEngine

engine = SpeechRecognitionEngine(model_size="base")
result = engine.transcribe("meeting.mp3")
print(result['text'])
```

### Example 2: Language-Specific Transcription
```python
# Transcribe Spanish audio
result = engine.transcribe("speech_spanish.wav", language="es")
print(f"Text: {result['text']}")
print(f"Language: {result['language']}")
```

### Example 3: Batch Processing
```python
# Transcribe all audio files in a directory
results = engine.batch_transcribe("./audio_samples/")

for filename, transcription in results.items():
    print(f"{filename}: {transcription}")
```

### Example 4: Segment Details with Timing
```python
result = engine.transcribe_with_confidence("audio.wav")

for segment in result['segments']:
    start = segment['start']
    end = segment['end']
    text = segment['text']
    print(f"[{start:.2f}s - {end:.2f}s] {text}")
```

### Example 5: Audio Translation
```python
# Transcribe foreign language and translate to English
result = engine.translate("japanese_audio.mp3")
print(f"Detected Language: {result['language']}")
print(f"English Translation: {result['text']}")
```

### Example 6: Audio Analysis
```python
from audio_processor import AudioProcessor

audio, sr = AudioProcessor.load_audio("audio.wav")

# Analyze features
features = AudioProcessor.extract_features(audio, sr)
print(f"Duration: {features['duration']:.2f}s")
print(f"RMS Energy: {features['rms_energy']:.4f}")

# Visualize
AudioProcessor.plot_waveform(audio, sr).show()
AudioProcessor.plot_spectrogram(audio, sr).show()
```

---

## 🎯 Real-World Applications

1. **Meeting Transcription** - Automatically transcribe business meetings
2. **Podcast/Video Transcription** - Convert audio content to text
3. **Customer Support** - Transcribe support call recordings
4. **Accessibility** - Generate captions for deaf/hard of hearing users
5. **Research** - Process interview recordings for analysis
6. **Documentation** - Create transcripts of lectures/presentations
7. **Multilingual Support** - Handle customer interactions in multiple languages

---

## ⚙️ Advanced Configuration

### Custom Model Settings
```python
# Use large model for maximum accuracy
engine = SpeechRecognitionEngine(model_size="large")

# Force specific language
result = engine.transcribe("audio.wav", language="zh")

# Translation task
result = engine.model.transcribe("audio.wav", task="translate")
```

### Audio Preprocessing Pipeline
```python
from audio_processor import AudioProcessor

# Load
audio, sr = AudioProcessor.load_audio("audio.wav")

# Preprocess
audio = AudioProcessor.trim_silence(audio, sr)
audio = AudioProcessor.normalize_audio(audio)

# Analyze
features = AudioProcessor.extract_features(audio, sr)
print(features)
```

---

## 🐛 Troubleshooting

### Issue: Model Download Failing
```bash
# Set cache directory
export WHISPER_MODELS=/path/to/cache
python examples.py
```

### Issue: Slow Performance
- Use smaller model: `model_size="tiny"` or `model_size="base"`
- Use GPU: Ensure PyTorch is installed with CUDA
- Reduce audio quality: Resample to 16kHz

### Issue: Poor Transcription Quality
- Use larger model: `model_size="medium"` or `model_size="large"`
- Ensure audio is clear and not heavily compressed
- Specify language if known

### Issue: Package Import Errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

---

## 📚 Additional Resources

- **Whisper Model Docs**: https://github.com/openai/whisper
- **Librosa Documentation**: https://librosa.org/
- **Streamlit Docs**: https://docs.streamlit.io/
- **PyTorch Audio**: https://pytorch.org/audio/

---

## 📈 Performance Tips

1. **GPU Support** - Install CUDA for 3-5x faster transcription
2. **Batch Processing** - Process multiple files efficiently
3. **Model Caching** - Models are cached after first download
4. **Audio Quality** - 16kHz mono is optimal for speech
5. **Silence Trimming** - Remove leading/trailing silence to speed up processing

---

## 🤝 Contributing

Feel free to extend this project with:
- Different ASR models (Google, Azure)
- Real-time streaming transcription
- Speaker identification
- Emotion detection
- Custom training pipelines

---

## 📄 License

MIT License - Feel free to use this project for personal and commercial use.

---

## 🎓 Learning Resources

This project demonstrates:
- ✅ Deep Learning with PyTorch
- ✅ Audio Signal Processing
- ✅ Machine Learning Model Usage
- ✅ Data Pipeline Development
- ✅ Web Interface Development (Streamlit)
- ✅ Error Handling and Logging

---

## 📞 Support

For issues, questions, or suggestions, please refer to the Whisper repository or modify this project according to your needs.

---

**Happy Transcribing! 🎙️**
