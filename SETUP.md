# Speech Recognition Project - Setup Guide

## 🚀 Quick Start (5 minutes)

### Step 1: Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Choose Your Interface

#### Option A: Web Interface (Easiest) ⭐
```bash
streamlit run app.py
```
Then open http://localhost:8501 in your browser.

#### Option B: Command Line
```bash
# Transcribe a file
python main.py transcribe audio.mp3

# Get help
python main.py --help
```

#### Option C: Record & Transcribe
```bash
# Record audio (5 seconds)
python record_audio.py quick

# Transcribe the recording
python examples.py
```

---

## 📋 What's Included

### Core Modules
- **`speech_recognition_engine.py`** - Main ASR engine
- **`audio_processor.py`** - Audio utilities
- **`record_audio.py`** - Microphone input
- **`main.py`** - CLI interface
- **`app.py`** - Web interface (Streamlit)

### Examples & Tests
- **`examples.py`** - Basic examples
- **`advanced_examples.py`** - Advanced use cases
- **`test_project.py`** - Unit tests

---

## 💻 Command-Line Usage

### Basic Transcription
```bash
python main.py transcribe audio.mp3
```

### With Language Specification
```bash
python main.py transcribe audio.wav -l es
```

### Using Different Model Sizes
```bash
# Fastest (lower accuracy)
python main.py transcribe audio.mp3 -m tiny

# Balanced (recommended)
python main.py transcribe audio.mp3 -m base

# Best quality (slow)
python main.py transcribe audio.mp3 -m large
```

### Batch Processing
```bash
python main.py batch-transcribe ./audio_samples/
```

### Translate to English
```bash
python main.py translate audio_spanish.mp3
```

### Analyze Audio
```bash
python main.py analyze audio.wav
```

### List Supported Languages
```bash
python main.py languages
```

### Different Output Formats
```bash
# Text output
python main.py transcribe audio.mp3 -o txt

# JSON with segments
python main.py transcribe audio.mp3 -o json

# VTT subtitle format
python main.py transcribe audio.mp3 -o vtt

# SRT subtitle format
python main.py transcribe audio.mp3 -o srt
```

---

## 🎤 Recording Audio

### Interactive Recording
```bash
python record_audio.py
```

Options:
1. Record for fixed duration
2. Record until silence detection
3. Exit

### Quick 5-Second Recording
```bash
python record_audio.py quick
```

Output: `sample_audio.wav`

---

## 🕸️ Web Interface Features

### Upload & Transcribe
- Drag-and-drop audio files
- Real-time transcription
- Download results as text

### Audio Analysis
- Waveform visualization
- Spectrogram
- Feature extraction

### Configuration
- Model size selection
- Language choice
- Task selection (transcribe/translate)

---

## 🐍 Python Usage Examples

### Example 1: Basic Transcription
```python
from speech_recognition_engine import SpeechRecognitionEngine

engine = SpeechRecognitionEngine(model_size="base")
result = engine.transcribe("audio.wav")
print(result['text'])
```

### Example 2: Language-Specific
```python
result = engine.transcribe("audio.wav", language="es")
print(f"Language: {result['language']}")
print(f"Text: {result['text']}")
```

### Example 3: Batch Processing
```python
results = engine.batch_transcribe("./audio_samples/")
for filename, text in results.items():
    print(f"{filename}: {text}")
```

### Example 4: Segment Details
```python
result = engine.transcribe_with_confidence("audio.wav")
for segment in result['segments']:
    print(f"[{segment['start']:.2f}s] {segment['text']}")
```

### Example 5: Audio Analysis
```python
from audio_processor import AudioProcessor

audio, sr = AudioProcessor.load_audio("audio.wav")

# Extract features
features = AudioProcessor.extract_features(audio, sr)
print(f"Duration: {features['duration']:.2f}s")
print(f"RMS Energy: {features['rms_energy']:.4f}")

# Visualize
AudioProcessor.plot_waveform(audio, sr).show()
AudioProcessor.plot_spectrogram(audio, sr).show()
```

---

## 🎯 Common Use Cases

### 1. Meeting Transcription
```bash
python main.py transcribe meeting_recording.mp3 -m medium
```

### 2. Podcast Processing
```bash
python main.py batch-transcribe ./podcasts/ -o json
```

### 3. Interview Transcription (Multiple Languages)
```bash
python main.py transcribe interview.wav -l auto
python main.py translate interview.wav
```

### 4. Audio Quality Check
```python
from audio_processor import AudioProcessor
audio, sr = AudioProcessor.load_audio("audio.wav")
features = AudioProcessor.extract_features(audio, sr)
print(features)
```

### 5. Subtitle Generation
```bash
python main.py transcribe video.mp4 -o vtt
```

---

## ⚙️ Configuration

Copy `.env.example` to `.env` and customize:

```bash
cp .env.example .env
```

Edit `.env` for:
- Default model size
- Sample rate
- Silence detection thresholds
- Output formats
- Logging levels

---

## 🧪 Testing

Run unit tests:
```bash
python test_project.py
```

---

## 📊 Performance Tips

### Speed Up Transcription
1. Use smaller model: `model_size="tiny"` or `"base"`
2. Use GPU: Ensure CUDA is installed
3. Reduce audio quality if acceptable

### Improve Accuracy
1. Use larger model: `model_size="large"`
2. Choose correct language if known
3. Use high-quality/clear audio

### Memory Management
1. Process large files in segments
2. Use batch processing efficiently
3. Clear cache: `rm -rf ~/.cache/whisper`

---

## 🔧 Troubleshooting

### Model Download Issues
```bash
# Set custom cache location
export WHISPER_CACHE=/path/to/cache
python main.py transcribe audio.mp3
```

### CUDA/GPU Issues
```bash
# Check PyTorch CUDA support
python -c "import torch; print(torch.cuda.is_available())"

# Force CPU mode
CUDA_VISIBLE_DEVICES="" python main.py transcribe audio.mp3
```

### Package Import Errors
```bash
pip install --upgrade -r requirements.txt
```

### Audio File Issues
- Ensure file format is supported: MP3, WAV, M4A, FLAC, OGG
- Check file is not corrupted
- Try converting: `ffmpeg -i input.mp3 -acodec pcm_s16le -ar 16000 output.wav`

---

## 📚 Project Structure

```
SpeechRecognition/
├── speech_recognition_engine.py    # Main ASR engine
├── audio_processor.py               # Audio utilities  
├── record_audio.py                  # Recording tool
├── main.py                          # CLI interface
├── app.py                           # Web interface
├── examples.py                      # Basic examples
├── advanced_examples.py             # Advanced examples
├── test_project.py                  # Unit tests
├── requirements.txt                 # Dependencies
├── .env.example                     # Config template
├── .gitignore                       # Git ignore rules
└── README.md                        # Full documentation
```

---

## 🌟 Next Steps

1. **Record Audio**: Use `record_audio.py` or provide your own
2. **Transcribe**: Try the web interface via `streamlit run app.py`
3. **Explore**: Check `examples.py` and `advanced_examples.py`
4. **Integrate**: Use the engine in your own Python projects
5. **Customize**: Modify models, settings, and preprocessing as needed

---

## 📖 Additional Resources

- [Whisper GitHub](https://github.com/openai/whisper)
- [Librosa Documentation](https://librosa.org/)
- [PyTorch Documentation](https://pytorch.org/docs/stable/index.html)
- [Streamlit Docs](https://docs.streamlit.io/)

---

## 💡 Tips & Tricks

### Faster First Run
The first run downloads the model (~1-3GB). This is cached locally:
- **Linux/Mac**: `~/.cache/whisper/`
- **Windows**: `C:\Users\<user>\AppData\Local\Cache\whisper\`

### Large Batch Processing
```bash
# Process many files and save results
for file in *.mp3; do
    python main.py transcribe "$file" -o txt
done
```

### Audio Preprocessing
```python
from audio_processor import AudioProcessor

audio, sr = AudioProcessor.load_audio("raw_audio.wav")
audio = AudioProcessor.trim_silence(audio, sr)
audio = AudioProcessor.normalize_audio(audio)
AudioProcessor.save_audio(audio, "clean_audio.wav", sr)
```

---

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] First example runs without errors
- [ ] Audio file available for testing
- [ ] Web interface opens in browser

---

**You're all set! Start transcribing! 🎤**
