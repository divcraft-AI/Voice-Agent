import speech_recognition as sr
import pyttsx3
import webbrowser
import sounddevice as sd
import soundfile as sf
import numpy as np
import os
import time

# Settings
SAMPLE_RATE = 44100
DURATION = 5  # Seconds to listen

def speak(text):
    """
    Convert text to speech
    """
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"TTS Error: {e}")

def listen():
    """
    Listen to microphone input using sounddevice and return text
    """
    print("\n" + "="*30)
    print(f"👂 Listening for {DURATION} seconds... Speak now!")
    print("="*30)
    
    try:
        # Record audio
        myrecording = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1)
        sd.wait()  # Wait until recording is finished
        print("Processing audio...")
        
        # Save to temporary file
        filename = "temp_command.wav"
        sf.write(filename, myrecording, SAMPLE_RATE)
        
        # Use SpeechRecognition to process the file
        r = sr.Recognizer()
        with sr.AudioFile(filename) as source:
            audio = r.record(source)
            
        # Clean up temp file
        if os.path.exists(filename):
            os.remove(filename)
            
        # Recognize
        command = r.recognize_google(audio)
        print(f"User said: {command}")
        return command.lower()
        
    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return "error"
    except Exception as e:
        print(f"Error: {e}")
        return ""

def main():
    """
    Main loop for voice assistant
    """
    print("="*50)
    print("🎤 VOICE YOUTUBE AGENT (SoundDevice Version)")
    print("="*50)
    
    speak("System online. I will listen for 5 seconds at a time.")
    
    while True:
        command = listen()
        
        if not command:
            continue
            
        if "open youtube" in command:
            print("Opening YouTube...")
            speak("Opening YouTube for you.")
            webbrowser.open("https://www.youtube.com")
            
        elif "exit" in command or "quit" in command or "stop" in command:
            print("Exiting...")
            speak("Goodbye!")
            break

if __name__ == "__main__":
    main()
