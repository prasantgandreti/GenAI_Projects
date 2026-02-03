import streamlit as st
import speech_recognition as sr
from gtts import gTTS
from translate import Translator
import os
import tempfile
import io

# Set page configuration
st.set_page_config(
    page_title="🌐 Voice Translator",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        margin-bottom: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'translator' not in st.session_state:
    st.session_state.translator = None
if 'recognizer' not in st.session_state:
    st.session_state.recognizer = sr.Recognizer()
if 'recognized_text' not in st.session_state:
    st.session_state.recognized_text = None
if 'translated_text' not in st.session_state:
    st.session_state.translated_text = None
if 'audio_file' not in st.session_state:
    st.session_state.audio_file = None

# 5 language choices for output
OUTPUT_LANGUAGES = {
    'Korean': 'ko',
    'English': 'en',
    'German': 'de',
    'Japanese': 'ja',
    'Hindi': 'hi'
}

# Input language options
INPUT_LANGUAGES = {
    'English': 'en',
    'Spanish': 'es',
    'French': 'fr',
    'German': 'de',
    'Chinese (Simplified)': 'zh-cn',
    'Japanese': 'ja',
    'Hindi': 'hi',
    'Korean': 'ko'
}


def capture_speech(input_lang_code):
    """Capture speech from microphone"""
    try:
        with st.spinner('🎤 Listening... Please speak clearly'):
            recognizer = st.session_state.recognizer
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source, timeout=10)
            
            with st.spinner('🔄 Processing audio...'):
                text = recognizer.recognize_google(audio, language=input_lang_code)
            
            return text
    
    except sr.UnknownValueError:
        st.error("❌ Could not understand audio. Please speak clearly and try again.")
        return None
    except sr.RequestError as e:
        st.error(f"❌ Error with recognition service: {e}")
        return None
    except Exception as e:
        st.error(f"❌ Error capturing speech: {e}")
        return None


def translate_text(text, source_lang, target_lang):
    """Translate text from source language to target language"""
    try:
        with st.spinner('🔄 Translating...'):
            # Create translator for the specific language pair
            translator = Translator(from_lang=source_lang, to_lang=target_lang)
            translated_text = translator.translate(text)
        
        return translated_text
    except Exception as e:
        st.error(f"❌ Error during translation: {e}")
        return None


def text_to_speech(text, target_lang_code, target_lang_name):
    """Convert text to speech and return audio bytes"""
    try:
        with st.spinner('🔄 Converting to speech...'):
            tts = gTTS(text=text, lang=target_lang_code, slow=False)
            
            # Save to bytes instead of file
            audio_bytes = io.BytesIO()
            tts.write_to_fp(audio_bytes)
            audio_bytes.seek(0)
        
        return audio_bytes
    
    except Exception as e:
        st.error(f"❌ Error converting to speech: {e}")
        return None


def main():
    # Main header
    st.markdown("<h1 class='main-header'>🌐 VOICE TRANSLATOR 🌐</h1>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Create two columns for language selection
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📥 Input Language")
        input_language = st.selectbox(
            "Select the language you'll be speaking in:",
            list(INPUT_LANGUAGES.keys()),
            key="input_lang_select"
        )
        input_lang_code = INPUT_LANGUAGES[input_language]

    with col2:
        st.subheader("📤 Output Language")
        output_language = st.selectbox(
            "Select the language you want to translate to:",
            list(OUTPUT_LANGUAGES.keys()),
            key="output_lang_select"
        )
        output_lang_code = OUTPUT_LANGUAGES[output_language]
    
    st.markdown("---")
    
    # Main translation section
    st.subheader("🎤 Voice Recording & Translation")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🎤 Record & Recognize", key="record_btn", use_container_width=True):
            recognized_text = capture_speech(input_lang_code)
            if recognized_text:
                st.session_state.recognized_text = recognized_text
                st.success(f"✓ Recognized text: {recognized_text}")
    
    with col2:
        if st.button("🗑️ Clear Results", key="clear_btn", use_container_width=True):
            st.session_state.recognized_text = None
            st.session_state.translated_text = None
            st.session_state.audio_file = None
            st.rerun()
    
    st.markdown("---")
    
    # Display recognized text
    if st.session_state.recognized_text:
        st.subheader("📝 Original Text")
        st.info(st.session_state.recognized_text)
        
        # Translate button
        if st.button("🔄 Translate", key="translate_btn", use_container_width=True):
            translated = translate_text(
                st.session_state.recognized_text,
                input_lang_code,
                output_lang_code
            )
            if translated:
                st.session_state.translated_text = translated
    
    # Display translated text
    if st.session_state.translated_text:
        st.markdown("---")
        st.subheader("🌍 Translated Text")
        st.success(st.session_state.translated_text)
        
        # Convert to speech button
        if st.button("🔊 Convert to Speech & Play", key="tts_btn", use_container_width=True):
            audio_bytes = text_to_speech(
                st.session_state.translated_text,
                output_lang_code,
                output_language
            )
            if audio_bytes:
                st.session_state.audio_file = audio_bytes
                st.success(f"✓ Audio generated for: {output_language}")
    
    # Display audio player
    if st.session_state.audio_file:
        st.markdown("---")
        st.subheader("🔊 Audio Playback")
        st.audio(st.session_state.audio_file, format="audio/mp3")
    
    # Sidebar with information
    with st.sidebar:
        st.markdown("### 📋 Instructions")
        st.markdown("""
        1. **Select Output Language**: Choose from 5 target languages
        2. **Select Input Language**: Choose the language you'll speak
        3. **Record**: Click the record button and speak clearly
        4. **Translate**: The text will be recognized and ready to translate
        5. **Convert**: Generate speech in the target language
        6. **Listen**: Play the translated audio
        """)
        
        st.markdown("---")
        st.markdown("### 🌍 Supported Languages")
        st.markdown("**Output (5 choices):**")
        for lang in OUTPUT_LANGUAGES.keys():
            st.markdown(f"- {lang}")
        
        st.markdown("**Input (8 choices):**")
        for lang in INPUT_LANGUAGES.keys():
            st.markdown(f"- {lang}")
        
        st.markdown("---")
        st.markdown("### ⚙️ Features")
        st.markdown("""
        - 🎤 Real-time voice recognition
        - 🔄 Instant translation
        - 🔊 Text-to-speech conversion
        - 💾 Audio playback
        """)


if __name__ == "__main__":
    main()

