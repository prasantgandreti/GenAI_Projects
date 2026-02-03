# 🌐 Voice Translator Application

A Python-based speech-to-speech translator that captures your voice, recognizes the language you're speaking in, translates it to your chosen language, and speaks the translation back to you.

## Features

✨ **Key Features:**
- 🎤 **Voice Input**: Capture speech using your microphone
- 🔤 **8 Input Languages**: English, Spanish, French, German, Chinese, Japanese, Hindi, Portuguese
- 🌍 **5 Output Languages**: Spanish, French, German, Japanese, Hindi
- 🔄 **Real-time Translation**: Google Translate API
- 🔊 **Audio Output**: Hear the translated text spoken in the target language
- 💬 **Interactive Menu**: User-friendly interface with clear prompts

## Installation

### Prerequisites
- Python 3.7 or higher
- Microphone connected to your computer
- Internet connection (for translation and speech synthesis)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: System Dependencies (Windows)

If you encounter issues with `pyaudio`, you may need to install it separately:

```bash
pip install pipwin
pipwin install pyaudio
```

**Alternative for Windows:** Use pre-built wheel files
- Download from [Unofficial Python Binaries](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
- Install with: `pip install path\to\pyaudio-xxx.whl`

## Usage

### Run the Application

```bash
python main.py
```

### How It Works

1. **Select Output Language**: Choose one of 5 output languages (Spanish, French, German, Japanese, or Hindi)
2. **Select Input Language**: Choose the language you'll be speaking in
3. **Speak**: Speak clearly into your microphone when prompted
4. **Wait for Translation**: The app will translate and convert to speech
5. **Listen**: Your translation will play automatically
6. **Repeat**: Choose to translate again or exit

## Application Flow

```
┌─────────────────────────────────┐
│ Select Output Language (5 opts) │
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│ Select Input Language (8 opts)  │
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│  Capture Speech from Microphone │
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│ Translate Text (Google Translate)
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│ Convert to Speech (Google TTS)  │
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│    Play Audio Output (mp3)      │
└─────────────────────────────────┘
```

## Supported Languages

### Input Languages (8 options)
- 🇺🇸 English
- 🇪🇸 Spanish
- 🇫🇷 French
- 🇩🇪 German
- 🇨🇳 Chinese (Simplified)
- 🇯🇵 Japanese
- 🇮🇳 Hindi
- 🇵🇹 Portuguese

### Output Languages (5 options)
- 🇪🇸 Spanish
- 🇫🇷 French
- 🇩🇪 German
- 🇯🇵 Japanese
- 🇮🇳 Hindi

## Troubleshooting

### Issue: Microphone not detected
**Solution**: Make sure your microphone is properly connected and recognized by Windows

### Issue: "Could not understand audio" error
**Solution**: 
- Speak clearly and closer to the microphone
- Reduce background noise
- Try again

### Issue: Audio file doesn't play automatically
**Solution**: 
- On Windows: Audio files are saved as `output_[language].mp3` in the current directory
- Manually open the mp3 file to listen
- Update Windows Media Player associations

### Issue: Translation API errors
**Solution**: 
- Check your internet connection
- The Google Translate API may have rate limits
- Wait a moment and try again

### Issue: PyAudio installation fails
**Solution**: 
- Try: `pip install pipwin && pipwin install pyaudio`
- Or download pre-built wheels for your Python version

## Dependencies

- **SpeechRecognition**: Google Speech Recognition API for audio-to-text
- **gtts**: Google Text-to-Speech for text-to-audio conversion
- **googletrans**: Google Translate API for text translation
- **pyaudio**: Audio input/output handling

## Notes

- All translations are done through Google Translate API
- Speech recognition uses Google's Cloud Speech-to-Text API
- Text-to-Speech uses Google's Cloud Text-to-Speech API
- Internet connection is required for all operations
- Audio files are saved in the current directory as MP3 files

## Example Usage

```
🌐 VOICE TRANSLATOR APPLICATION 🌐
==================================================

==================================================
SELECT OUTPUT LANGUAGE (5 Choices)
==================================================
1. Spanish
2. French
3. German
4. Japanese
5. Hindi
==================================================
Enter your choice (1-5): 1

✓ Output language selected: Spanish

==================================================
SELECT INPUT LANGUAGE
==================================================
1. English
2. Spanish
...
==================================================
Enter your choice (1-8): 1

✓ Input language selected: English

🎤 Listening... (Please speak clearly)
(speak something like "Hello, how are you?")

✓ Recognized text: Hello, how are you?

🔄 Translating...
✓ Translated text: Hola, ¿cómo estás?

🔄 Converting to speech...
✓ Speech file created: output_Spanish.mp3
🔊 Playing audio...

✅ Translation complete!
==================================================

Do you want to translate again? (yes/no): no

👋 Thank you for using Voice Translator!
```

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to enhance this application by:
- Adding more languages
- Improving error handling
- Adding a GUI interface
- Implementing batch translation
- Adding language auto-detection

## Author

Created for Speech-to-Speech Translation

Enjoy translating! 🌍
