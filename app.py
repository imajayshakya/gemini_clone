from flask import Flask, render_template, request, jsonify
from core_chat import GeminiChat
import os

app = Flask(__name__)

try:
    chat_bot = GeminiChat(model_name='models/gemini-2.5-flash')
except (ValueError, RuntimeError) as e:
    print(f"FATAL: Could not initialize GeminiChat. {e}")
    chat_bot = None 

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    # Check if the bot was initialized successfully
    if not chat_bot:
        return jsonify({'error': 'Chatbot is not initialized. Check server logs.'}), 500

    try:
        # Get the user's message from the request
        user_message = request.json.get('message')
        if not user_message:
            return jsonify({'error': 'No message provided.'}), 400

        # Get the response from our GeminiChat class
        response_text = chat_bot.send_message(user_message)
        
        # Return the response as JSON
        return jsonify({'response': response_text})

    except Exception as e:
        # --- KEY CHANGE: CATCH ALL ERRORS AND LOG THEM ---
        # This will catch any unexpected error during the process
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print(f"ERROR IN /chat ROUTE: {e}")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        # Return a clear error message to the frontend
        return jsonify({'error': 'An internal server error occurred.'}), 500

if __name__ == '__main__':
    # Use 0.0.0.0 to make it accessible on your local network
    app.run(host='0.0.0.0', port=8080, debug=True)