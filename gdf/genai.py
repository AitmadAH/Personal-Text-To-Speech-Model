import os
import base64
from google import genai

# Key file me mat likho. Pehle PowerShell me ye chalao:
# $env:GEMINI_API_KEY="tumhari-asli-AI-Studio-key"
# Phir usi window me: python genai.py

api_key = os.environ.get("GEMINI_API_KEY", "")
if not api_key:
    raise SystemExit("ERROR: GEMINI_API_KEY set nahi hai. Pehle PowerShell me $env:GEMINI_API_KEY=... chalao, phir dobara run karo.")

client = genai.Client(
    api_key=api_key
)

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[
        {
            "type": "user_input",
            "content": [
                {
                    "type": "text",
                    "text": """Before takeoff, the cabin lights go dark. It is not to help you sleep. It is to save your life.

Takeoff and landing are the most dangerous minutes of your flight. That is when something is most likely to go wrong.

Your eyes need time to adjust to darkness. Five to ten minutes, at least. So the crew dims the lights early, especially at night.

Now the glowing exit signs and the lights along the floor stand out. In smoke, you can lose most of your sense of direction — those lights are your way out.

It also lets the crew see outside. Through a dark window, they can spot fire or debris before opening a door.

So next time the lights go down, do not close your eyes. Your eyes are already getting ready — just in case.""",
                    "annotations": [
                        {
                            "type": "speech_metadata",
                            "style": "cinematic, energetic, engaging documentary narration"
                        }
                    ]
                }
            ]
        }
    ],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": [
            {"voice": "Sulafat"}
        ]
    },
)

# Save the generated WAV audio
audio_data = base64.b64decode(interaction.output_audio.data)

with open("parachute_voiceover.wav", "wb") as f:
    f.write(audio_data)

print("✅ Audio generated successfully!")
print("📁 Saved as:Stuck in lightning.wav")
