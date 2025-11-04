import os
import google.generativeai as genai
from dotenv import load_dotenv

def list_available_models():
    """
    Lists all generative models available to the configured API key
    that support the 'generateContent' method.
    """
    try:
        load_dotenv()
        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            print("API key not found in .env file.")
            return

        genai.configure(api_key=api_key)

        print("Fetching available models...\n")
        
        # List all models and filter for the ones that can generate text
        found_models = False
        for model in genai.list_models():
            if 'generateContent' in model.supported_generation_methods:
                print(f"- {model.name}")
                found_models = True
        
        if not found_models:
            print("No models supporting 'generateContent' were found for your API key.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    list_available_models()
