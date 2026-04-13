"""
Streamlit Web Interface for Speech Recognition
Provides an interactive web UI for transcribing audio files
"""

import streamlit as st
from speech_recognition_engine import SpeechRecognitionEngine
from audio_processor import AudioProcessor
import os
import tempfile
from pathlib import Path
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for Streamlit


# Page configuration
st.set_page_config(
    page_title="Speech Recognition",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .title { font-size: 3em; color: #1f77b4; }
    .subtitle { font-size: 1.5em; color: #666; }
    .success { color: #28a745; }
    .error { color: #dc3545; }
    </style>
    """, unsafe_allow_html=True)


@st.cache_resource
def load_model(model_size="base"):
    """Load speech recognition model (cached)"""
    return SpeechRecognitionEngine(model_size=model_size)


def main():
    """Main Streamlit app"""
    
    # Header
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown('<div class="title">🎤 Speech Recognizer</div>', unsafe_allow_html=True)
        st.markdown("Transform audio to text with AI-powered speech recognition", 
                   help="Uses OpenAI's Whisper model")
    
    # Important notice on first run
    with st.info():
        st.markdown("""
        ⚠️ **First Run Notice**: 
        - Model download: 2-5 minutes (happens once)
        - Processing time depends on audio length and model size
        - **Tiny** model: ~1-2x real-time (fast)
        - **Base** model: ~5-10x real-time (balanced) ✓ Recommended
        - **Large** model: ~20x+ real-time (most accurate)
        """)
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        model_size = st.radio(
            "Model Size",
            ["tiny", "base", "small", "medium", "large"],
            index=1,
            help="Larger models are more accurate but slower"
        )
        
        language = st.selectbox(
            "Language (auto-detect if None)",
            [None, "en", "es", "fr", "de", "zh", "ja", "ko"],
            help="Select language or leave as None for auto-detection"
        )
        
        task = st.radio(
            "Task",
            ["Transcribe", "Translate"],
            help="Translate to English or just transcribe"
        )
        
        show_details = st.checkbox("Show segment details")
        show_features = st.checkbox("Show audio features")
    
    # Main content area
    tab1, tab2, tab3 = st.tabs(["📤 Upload & Transcribe", "📊 Audio Analysis", "ℹ️ About"])
    
    # Tab 1: Upload and Transcribe
    with tab1:
        st.subheader("Upload Audio File")
        
        uploaded_file = st.file_uploader(
            "Choose an audio file",
            type=["mp3", "wav", "m4a", "flac", "ogg"]
        )
        
        if uploaded_file is not None:
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(
                delete=False, 
                suffix=Path(uploaded_file.name).suffix
            ) as tmp_file:
                tmp_file.write(uploaded_file.getbuffer())
                tmp_path = tmp_file.name
            
            try:
                # Display audio player
                st.audio(uploaded_file)
                
                # Process button
                if st.button("🎯 Transcribe Audio", key="transcribe_btn"):
                    try:
                        progress_bar = st.progress(0)
                        status_text = st.empty()
                        
                        # Load model
                        status_text.text("📥 Loading model (first time may take 2-5 minutes)...")
                        progress_bar.progress(10)
                        engine = load_model(model_size)
                        
                        status_text.text("🎤 Processing audio...")
                        progress_bar.progress(50)
                        
                        # Transcribe
                        if task == "Transcribe":
                            result = engine.transcribe(tmp_path, language=language)
                        else:
                            result = engine.translate(tmp_path)
                        
                        progress_bar.progress(90)
                        
                        # Display results
                        status_text.text("✓ Done!")
                        progress_bar.progress(100)
                        
                        st.success("✓ Transcription Complete!")
                        
                        # Language info
                        col1, col2 = st.columns(2)
                        with col1:
                            st.info(f"**Language Detected:** {result.get('language', 'Unknown').upper()}")
                        
                        # Main transcription text
                        st.subheader("📝 Transcription")
                        st.text_area(
                            "Full Text:",
                            value=result["text"],
                            height=150,
                            disabled=True
                        )
                        
                        # Download transcription
                        st.download_button(
                            label="📥 Download as Text",
                            data=result["text"],
                            file_name="transcription.txt",
                            mime="text/plain"
                        )
                        
                        # Segment details
                        if show_details and "segments" in result:
                            st.subheader("📋 Segment Details")
                            
                            segments_data = []
                            for seg in result["segments"]:
                                segments_data.append({
                                    "Start (s)": f"{seg['start']:.2f}",
                                    "End (s)": f"{seg['end']:.2f}",
                                    "Duration (s)": f"{seg['end'] - seg['start']:.2f}",
                                    "Text": seg["text"].strip()
                                })
                            
                            st.dataframe(segments_data, use_container_width=True)
                        
                        # Audio features
                        if show_features:
                            st.subheader("🎵 Audio Features")
                            
                            audio, sr = AudioProcessor.load_audio(tmp_path)
                            audio_trimmed = AudioProcessor.trim_silence(audio, sr)
                            features = AudioProcessor.extract_features(audio_trimmed, sr)
                            
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.metric("Duration", f"{features['duration']:.2f}s")
                            with col2:
                                st.metric("RMS Energy", f"{features['rms_energy']:.4f}")
                            with col3:
                                st.metric("MFCC Mean", f"{features['mfcc_mean']:.4f}")
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                st.metric("Spectral Centroid Mean", f"{features['spectral_centroid_mean']:.0f}")
                            with col2:
                                st.metric("Zero Crossing Rate Mean", f"{features['zero_crossing_rate_mean']:.4f}")
                    
                    except Exception as e:
                        st.error(f"❌ Transcription Error: {str(e)}")
                        st.warning("💡 Tips:\n- First run downloads the model (2-5 minutes)\n- Check internet connection\n- Try a smaller model size\n- Ensure audio file is valid")
            
            finally:
                # Clean up temp file
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)
        
        else:
            st.info("👆 Please upload an audio file to get started!")
    
    # Tab 2: Audio Analysis
    with tab2:
        st.subheader("Audio Analysis Tools")
        
        uploaded_file = st.file_uploader(
            "Choose an audio file for analysis",
            type=["mp3", "wav", "m4a", "flac", "ogg"],
            key="analysis_uploader"
        )
        
        if uploaded_file is not None:
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=Path(uploaded_file.name).suffix
            ) as tmp_file:
                tmp_file.write(uploaded_file.getbuffer())
                tmp_path = tmp_file.name
            
            try:
                st.audio(uploaded_file)
                
                if st.button("🔍 Analyze Audio", key="analyze_btn"):
                    audio, sr = AudioProcessor.load_audio(tmp_path)
                    
                    # Visualizations
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("Waveform")
                        fig = AudioProcessor.plot_waveform(audio, sr)
                        st.pyplot(fig)
                    
                    with col2:
                        st.subheader("Spectrogram")
                        fig = AudioProcessor.plot_spectrogram(audio, sr)
                        st.pyplot(fig)
                    
                    # Features
                    st.subheader("Audio Features")
                    audio_trimmed = AudioProcessor.trim_silence(audio, sr)
                    features = AudioProcessor.extract_features(audio_trimmed, sr)
                    
                    feature_cols = st.columns(3)
                    for idx, (name, value) in enumerate(features.items()):
                        with feature_cols[idx % 3]:
                            st.metric(name, f"{value:.4f}")
            
            except Exception as e:
                st.error(f"❌ Analysis Error: {str(e)}")
                st.warning("Failed to analyze audio. Please ensure the file is valid.")
            
            finally:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)
    
    # Tab 3: About
    with tab3:
        st.subheader("About This Application")
        
        st.markdown("""
        ### Speech Recognition Engine
        
        This application uses **OpenAI's Whisper Model** for accurate speech-to-text conversion.
        
        #### Features:
        - 🎤 **Multilingual Support** - Transcribes in 99+ languages
        - 🗣️ **Translation** - Translate foreign languages to English
        - 📊 **Audio Analysis** - Extract and visualize audio features
        - 🎵 **Waveform & Spectrogram Visualization**
        
        #### Supported Languages:
        **English, Spanish, French, German, Italian, Portuguese, Dutch, Russian, 
        Chinese (Simplified & Traditional), Japanese, Korean, Arabic, Hindi, 
        Turkish, Polish, and many more!**
        
        #### Model Sizes:
        - **Tiny** (39M) - Fastest, lowest accuracy
        - **Base** (74M) - Balanced speed and accuracy ⭐ Recommended
        - **Small** (244M) - High accuracy
        - **Medium** (769M) - Very high accuracy
        - **Large** (1.5B) - Highest accuracy
        
        #### How to Use:
        1. 📤 Upload an audio file (MP3, WAV, M4A, FLAC, OGG)
        2. ⚙️ Configure model size and language in the sidebar
        3. 🎯 Click "Transcribe Audio" to process
        4. 📝 View, copy, or download the transcription
        
        #### Tips:
        - Clear audio produces better results
        - Larger models are more accurate but slower
        - Auto-detection works well for most languages
        - Use the analysis tab to inspect audio quality
        """)
        
        st.divider()
        
        st.info("""
        **Built with:**
        - OpenAI Whisper
        - Librosa
        - Streamlit
        - PyTorch
        """)


if __name__ == "__main__":
    main()
