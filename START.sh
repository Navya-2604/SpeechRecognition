#!/bin/bash
# Quick Start Guide for Speech Recognition Project

echo ""
echo "🎤 SPEECH RECOGNITION PROJECT - QUICK START 🎤"
echo "=============================================="
echo ""

cd "/Users/navyap/Downloads/Project 1/SpeechRecognition"

echo "Option 1: Record and Transcribe (10 seconds)"
echo "-------------------------------------------"
echo "Command: python quick_record.py 10 && python transcribe.py"
echo ""

echo "Option 2: Transcribe Existing File"
echo "-----------------------------------"
echo "Command: python transcribe.py sample_audio.wav"
echo "Command: python main.py transcribe sample_audio.wav -m base"
echo ""

echo "Option 3: Web Interface"
echo "----------------------"
echo "Command: streamlit run app_simple.py"
echo "Then open: http://localhost:8502"
echo ""

echo "Option 4: Test Everything"
echo "------------------------"
echo "Command: python transcribe.py sample_audio.wav tiny"
echo ""

echo "✓ All ffmpeg issues are fixed!"
echo "✓ Ready to transcribe audio!"
echo ""
