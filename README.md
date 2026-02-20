# Static Voice Agent

A simple terminal-based voice agent example that uses a recorded audio buffer. It allows you to speak to an AI assistant, transcribe your speech, generate an intelligent response, and play it back as audio. 

The pipeline includes an English assistant that can hand off to a Hindi-speaking agent depending on the language spoken by the user. It also includes a `get_weather` tool integration to demonstrate function calling.

## Features
- **Terminal Audio Recording**: Non-blocking audio recording in your terminal using `curses` and `sounddevice`.
- **Automatic Transcription**: Transcribes your recorded audio automatically before processing.
- **Multi-Agent Workflow**: Includes a base English Assistant agent with a localized Hindi agent fallback (using `gpt-5-mini`).
- **Function Calling**: The agent can call a `get_weather` tool when asked about the weather in specific cities.
- **Audio Playback**: Streams the generated voice response directly to an audio player.

## Requirements
- Python 3.10+ (Recommended)
- **PortAudio** (required by `sounddevice`). On macOS, you can install it via Homebrew:
  ```bash
  brew install portaudio
  ```
- Install Python dependencies:
  ```bash
  pip install -r requirements.txt
  ```
- **Environment variables**: Create or modify the `.env` file in the root directory to ensure you have your required API keys (e.g., `OPENAI_API_KEY`) set up.

## Usage

Run the agent with the following command:

```bash
python main.py
```

### Steps:
1. Press `<spacebar>` to start recording your voice.
2. Speak into your microphone. Try prompts like:
   - *"Tell me a joke"* (will respond with a joke)
   - *"What's the weather in Tokyo?"* (will trigger the `get_weather` tool)
   - *"कैसे हो आप?"* (will cleanly hand off to the Hindi agent)
3. Press `<spacebar>` again to stop recording.
4. The agent will transcribe your speech, decide on the appropriate response flow, and stream the audio response back to you.

## Project Structure
- `main.py`: The entry point for the application. Defines the agents, the `get_weather` function tool, and the `VoicePipeline`.
- `util.py`: Contains utility functions for terminal-based, non-blocking audio recording (`record_audio`) and audio streaming playback (`AudioPlayer`).
- `requirements.txt`: Python package dependencies.
- `.env`: Environment variables configuration file.
