import os
import google.generativeai as genai
from dotenv import load_dotenv

class GeminiChat:
    """
    A class to handle interactions with the Google Gemini API.
    """
    def __init__(self, model_name='models/gemini-pro-latest', api_key=None):
        load_dotenv()
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")

        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env file.")

        try:
            genai.configure(api_key=self.api_key)
            
            # Note: Safety settings are temporarily removed for simpler debugging.
            self.model = genai.GenerativeModel(model_name=model_name)
            
            # System instructions are also simplified for now.
            self.chat = self.model.start_chat(history=[])
            print(f"Successfully initialized model: {model_name}")

        except Exception as e:
            raise RuntimeError(f"Failed to initialize the Gemini model. Error: {e}")

    def send_message(self, message):
        """
        Sends a message to the Gemini chat model and gets the response.
        """
        print("--- Attempting to send message to Gemini API ---")
        try:
            response = self.chat.send_message(message)
            print("--- Received response from Gemini API ---")
            
            # Check if the response has any content.
            # This is a simpler check for blocked content.
            if not response.parts:
                print("--- API response was empty or blocked ---")
                return "Error: The API returned an empty response. It might have been blocked for safety reasons."
                
            return response.text
            
        except Exception as e:
            # --- THIS IS THE MOST IMPORTANT PART ---
            # This will catch ANY error during the API call and print it.
            print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
            print(f"CRITICAL ERROR in send_message: {e}")
            print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
            return "Error: A critical error occurred. Check the server terminal for details."

# Main execution block for direct testing
# if __name__ == '__main__':
#     print("--- Core Chat Test ---")
#     print("Enter 'quit' to exit.")

#     try:
#         chat_bot = GeminiChat()
#         while True:
#             user_input = input("You: ")
#             if user_input.lower() == 'quit':
#                 break
#             response_text = chat_bot.send_message(user_input)
#             print(f"Bot: {response_text}")
#     except (ValueError, RuntimeError) as e:
#         print(f"Error: {e}")

