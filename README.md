# Text to Speech – Gemini AI Voice Generator

A lightweight Python text-to-speech script that uses Google's Gemini text-to-speech model to turn written text into a WAV voiceover.

The script currently generates a voiceover from the sample text inside `genai.py` and saves the audio as `parachute_voiceover.wav`.

## Features

- Generates speech from text using Google's Gemini TTS model.
- Supports the Google voice names listed in [`30 Google Voices.txt`](gdf/30%20Google%20Voices.txt).
- Lets you choose a voice and describe the narration style.
- Exports generated audio as a WAV file.
- Uses an environment variable for the API key instead of hard-coding credentials.

## Requirements

- Python 3.9 or newer
- A Google Gemini API key with access to the selected TTS model
- Internet connection

## Project structure

```text
.
└── gdf/
    ├── genai.py
    └── 30 Google Voices.txt
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

Replace the URL and folder name with your GitHub repository details.

### 2. Install the dependency

```bash
python -m pip install --upgrade google-genai
```

### 3. Set your Gemini API key

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

**macOS / Linux:**

```bash
export GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

Keep the key private. Do not paste it into your Python file or commit it to GitHub.

## Run

From the repository root, run:

```bash
python gdf/genai.py
```

The generated audio is saved as:

```text
parachute_voiceover.wav
```

The output file is written to the current working directory (the directory from which you run the command).

## Choose a different voice

Open `gdf/genai.py` and change the voice name in the `speech_config` section:

```python
"speech_config": [
    {"voice": "Sulafat"}
]
```

For example, replace `Sulafat` with `Zephyr`, `Puck`, `Charon`, or another voice listed in `gdf/30 Google Voices.txt`.

The voice descriptions in that text file are Google's short descriptions, such as “Bright”, “Warm”, and “Friendly”.

## Customize the narration

In `gdf/genai.py`, replace the sample text in the `text` field with the text you want to convert into speech.

You can also change the narration style in the `speech_metadata` section. The current example uses:

```text
cinematic, energetic, engaging documentary narration
```

Try a style that suits your project, such as calm, conversational, informative, or dramatic narration.

## Troubleshooting

- **`GEMINI_API_KEY set nahi hai`** — Set the environment variable in the same terminal window where you run the script.
- **Authentication or permission error** — Check that the API key is valid and has access to the model.
- **Model or API error** — Confirm that the model and API features used by the script are currently available to your account and supported by your installed `google-genai` SDK.
- **Dependency error** — Run `python -m pip install --upgrade google-genai` using the same Python installation that runs the script.

## Security

- Never commit your Gemini API key.
- If a key is accidentally published, revoke it and create a new one.
- Consider adding generated audio files and local environment files to `.gitignore` if you do not want to publish them.

Example `.gitignore`:

```gitignore
.env
*.wav
__pycache__/
.venv/
```

## Current project scope

This repository currently contains a Python script and a text file listing voice names. It is a simple script-based generator; it does not currently include a graphical interface, a web app, batch processing, or audio-upload features.

## License

Add a license file before presenting this project as open source. Until a license is added, the repository's reuse terms are not explicitly defined.
