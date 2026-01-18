try:
    import speech_recognition as sr
    print("SpeechRecognition: INSTALLED")
except ImportError:
    print("SpeechRecognition: MISSING")

try:
    import pyttsx3
    print("pyttsx3: INSTALLED")
except ImportError:
    print("pyttsx3: MISSING")

try:
    import sounddevice as sd
    print("sounddevice: INSTALLED")
except ImportError:
    print("sounddevice: MISSING")

try:
    import soundfile as sf
    print("soundfile: INSTALLED")
except ImportError:
    print("soundfile: MISSING")

try:
    import webbrowser
    print("webbrowser: INSTALLED")
except ImportError:
    print("webbrowser: MISSING")
