# Voice-Activated YouTube Assistant

A simple yet powerful Python agent that listens to your voice commands and interacts with your browser. Currently supports opening YouTube via voice command.

## Features
- **Voice Activation**: Listens for commands using your microphone.
- **Privacy-Focused**: Processes audio in short 5-second bursts locally using Google Speech Recognition.
- **Smart Response**: Speaks back to confirm actions.
- **Python 3.14 Compatible**: Uses `sounddevice` to ensure compatibility with the latest Python versions.

## Requirements
- Python 3.x
- Microphone
- Internet connection (for Google Speech Recognition)

## Installation

1.  **Clone the repository** (or download the files):
    ```bash
    git clone <your-repo-url>
    cd voice-youtube-agent
    ```

2.  **Install Dependencies**:
    ```bash
    pip install speechrecognition pyttsx3 sounddevice soundfile numpy
    ```

## Usage

1.  Run the agent:
    ```bash
    python voice_youtube_agent.py
    ```

2.  Wait for the system to say "System online".

3.  When you see the prompt **"👂 Listening for 5 seconds..."**, speak clearly:
    > "Open YouTube"

4.  The agent will confirm and open YouTube in your default browser.

5.  To exit, say **"Exit"**, **"Quit"**, or **"Stop"**.

## Troubleshooting
- **Microphone issues**: Ensure your microphone is set as the default recording device in Windows settings.
- **"SpeechRecognition missing"**: Run `pip install SpeechRecognition`.
