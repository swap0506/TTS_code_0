from services.tts_service import generate_speech

print("Testing Hindi female...")
print(
    generate_speech(
        text="नमस्ते, यह हिंदी आवाज़ का परीक्षण है।",
        language="hi",
        gender="female",
    )
)

print("Testing English male...")
print(
    generate_speech(
        text="Hello, this is an English voice test.",
        language="en",
        gender="male",
    )
)