# Gemini AI Chatbot

A simple, self-hosted web chatbot that uses the Google Gemini API to provide intelligent, conversational responses. This project is built with a Python backend (Flask) and a clean HTML/CSS/JavaScript frontend.

![Screenshot of the chatbot interface](https://i.imgur.com/placeholder.png) 
*(Suggestion: Replace this with a screenshot of your running application!)*

---

## 🚀 Features

* **Real-time Conversation:** A clean, minimal chat interface for talking with the AI.
* **Powered by Gemini:** Uses Google's powerful Gemini model via the official API.
* **Simple Stack:** Easy to understand and deploy, using Flask for the backend and standard web technologies for the frontend.
* **Asynchronous:** (Assuming `script.js` uses `fetch`) The frontend communicates with the backend without reloading the page.

---

## 🛠️ Technologies Used

* **Backend:** Python
    * **Flask:** A lightweight web framework to serve the app and handle API requests.
    * **google-generativeai:** The official Google Python SDK for the Gemini API.
    * **python-dotenv:** For managing environment variables (like your API key) securely.
* **Frontend:**
    * HTML (`templates/index.html`)
    * CSS (`static/css/style.css`)
    * JavaScript (`static/js/script.js`)

---

## ⚙️ Setup and Installation

Follow these steps to get your chatbot running locally.

### 1. Prerequisites

* Python 3.8 or newer
* `pip` (Python package installer)
* A Google Gemini API Key

### 2. Get Your Gemini API Key

This is the most important step. Your API key is **free**.

1.  Go to **[Google AI Studio](https://aistudio.google.com/app/apikey)**.
2.  Sign in with your Google account.
3.  Click "**Create API key**".
4.  Copy the generated API key.

### 3. Clone & Set Up the Project

1.  **Clone the repository (or use your existing folder):**
    ```bash
    git clone [https://github.com/your-username/ChatBot.git](https://github.com/your-username/ChatBot.git)
    cd ChatBot
    ```

2.  **Create a Python virtual environment:**
    * **On Windows (in PowerShell):**
        ```powershell
        python -m venv venv
        .\venv\Scripts\Activate.ps1
        ```
    * **On macOS/Linux:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Create the `.env` file:**
    This file will securely store your API key. Create a new file named `.env` in the root of your `ChatBot` directory and add the following line, pasting your key inside the quotes:
    ```
    GEMINI_API_KEY='YOUR_API_KEY_HERE'
    ```

4.  **Create and install requirements:**
    Create a file named `requirements.txt` in the root of your directory.

    **`requirements.txt`:**
    ```
    flask
    google-generativeai
    python-dotenv
    ```

    Now, install these packages using `pip`:
    ```bash
    pip install -r requirements.txt
    ```

---

## ▶️ How to Run

With your virtual environment activated and dependencies installed, simply run the main application file:

```bash
python app.py