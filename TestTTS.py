import google.generativeai as genai
from PIL import Image
from gtts import gTTS
import os
import platform

# Configure Gemini
genai.configure(api_key="API_KEY")

# Initialize the Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

def speak_text(text: str, filename="response.mp3"):
    """
    Convert text to speech using gTTS and play it automatically.
    """
    try:
        tts = gTTS(text=text, lang='en')
        tts.save(filename)
        print(f"🔊 Audio saved as '{filename}'")

        # Play audio depending on OS
        system = platform.system()
        if system == "Windows":
            os.system(f"start {filename}")
        elif system == "Darwin":  # macOS
            os.system(f"open {filename}")
        else:  # Linux
            os.system(f"xdg-open {filename}")
    except Exception as e:
        print(f"Speech error: {e}")

def classify_residue(image_path: str):
    try:
        img = Image.open(image_path)

        prompt = """
        You are an expert in waste material classification.
        1. Describe what you see in this image in one paragraph.
        2. Then, based on the visual features, classify the main object 
           as either 'plastic residue' or 'aluminium residue'.
        3. If unsure, say 'uncertain'.
        Format your answer as:
        Description: ...
        Classification: ...
        """

        response = model.generate_content([prompt, img])

        print("\n--- AI Response ---")
        print(response.text)

        # Speak the AI's response
        speak_text(response.text)

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    image_path = "PATH"
    classify_residue(image_path)
