# ImageGen Copilot Instructions

## Project Overview
ImageGen is a Python application for voice-controlled image generation. It leverages speech recognition to interpret user commands, generates images using external APIs, and provides audio feedback via text-to-speech.

## Architecture
- **Speech Input**: `speechrecognition` library captures audio from microphone via `pyaudio`.
- **Command Processing**: Parses voice input into actionable commands for image generation.
- **Image Generation**: Integrates with external image generation services (e.g., OpenAI DALL-E, not yet implemented).
- **Audio Output**: `pyttsx3` library converts text responses to speech.

Data flow: Voice command → Text transcription → Command interpretation → API call → Image output → TTS confirmation.

## Development Workflow
- **Environment Setup**: Use conda for Python environment management. Avoid standard venv if activation fails; prefer conda environments.
- **Dependency Installation**: Run `pip install speechrecognition pyaudio pyttsx3` in the conda terminal.
- **Running the App**: (Main script not yet created; anticipate a `main.py` that initializes speech recognition loop.)

## Key Files
- `README.md`: Project title and basic description.

## Conventions
- Package management via pip in conda environment.
- Audio handling requires microphone access and speaker output.

## Integration Points
- External image generation APIs (to be added).
- System audio devices for input/output.