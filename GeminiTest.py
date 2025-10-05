import google.generativeai as genai
from PIL import Image

# Configure the Gemini API
genai.configure(api_key="KEY")  # Or use environment variable

# Load Gemini 1.5 Pro (supports image + text input)
model = genai.GenerativeModel("gemini-2.5-flash")

def classify_residue(image_path: str):
    """
    Describe the image and classify it as plastic or aluminium residue.
    """
    try:
        img = Image.open(image_path)

        prompt = """
        You are an expert in waste material classification on a Mars mission.
        1. Describe briefly what you see in this image.
        2. Then, based on the visual features, classify the main object 
           as either 'plastic residue' or 'aluminium residue' and how confident are you in your guess.
        3. If unsure, say 'other' or 'uncertain'.
        4. Assume that most metalic looking objects are aluminium.
        Return your answer in this format:
        Description: <text>
        Confidence Level: <percentage>%
        Classification: <plastic / aluminium / other / uncertain>
        """

        response = model.generate_content([prompt, img])

        print("\n--- AI Response ---")
        print(response.text)

    except Exception as e:
        print(f"Error: {e}")

# Example usage:
if __name__ == "__main__":
    image_path = "C:/Users/dante/OneDrive/Documentos/UDEM/PEF/MarteScrap.jpg"
    classify_residue(image_path)
