document.addEventListener('DOMContentLoaded', () => {
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const chatWindow = document.getElementById('chat-window');
    const typingIndicator = document.getElementById('typing-indicator');

    // Handle form submission
    chatForm.addEventListener('submit', function(event) {
        event.preventDefault();
        const message = userInput.value.trim();
        if (message) {
            appendUserMessage(message);
            sendMessageToServer(message);
            userInput.value = '';
            userInput.style.height = 'auto';
        }
    });

    // Auto-resize textarea
    userInput.addEventListener('input', function () {
        this.style.height = 'auto';
        this.style.height = (this.scrollHeight) + 'px';
    });
    
    // Submit on Enter key
    userInput.addEventListener('keydown', function(event) {
        if (event.key === 'Enter' && !event.shiftKey) {
            event.preventDefault();
            chatForm.dispatchEvent(new Event('submit'));
        }
    });

    function appendUserMessage(message) {
        const userMessageDiv = document.createElement('div');
        userMessageDiv.classList.add('chat-message', 'user-message');
        userMessageDiv.textContent = message;
        chatWindow.appendChild(userMessageDiv);
        chatWindow.scrollTop = chatWindow.scrollHeight;
    }

    function sendMessageToServer(message) {
        typingIndicator.style.display = 'flex';
        chatWindow.scrollTop = chatWindow.scrollHeight;

        fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: message }),
        })
        .then(response => {
            if (!response.ok) {
                // If server responds with an error status (like 500)
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            typingIndicator.style.display = 'none';
            const botMessageDiv = document.createElement('div');
            botMessageDiv.classList.add('chat-message', 'bot-message');

            // --- KEY CHANGE: ADDED A CHECK FOR A VALID RESPONSE ---
            // This prevents the "marked(): input is undefined" crash.
            if (data && data.response) {
                const formattedResponse = marked.parse(data.response);
                botMessageDiv.innerHTML = formattedResponse;
            } else {
                // Display the generic error if the response is malformed
                botMessageDiv.textContent = data.error || 'Sorry, something went wrong. The server returned an invalid response.';
                botMessageDiv.classList.add('error');
            }
            // --- END OF KEY CHANGE ---
            
            chatWindow.appendChild(botMessageDiv);
            chatWindow.scrollTop = chatWindow.scrollHeight;
        })
        .catch((error) => {
            console.error('Fetch Error:', error);
            typingIndicator.style.display = 'none';
            const errorMessageDiv = document.createElement('div');
            errorMessageDiv.classList.add('chat-message', 'bot-message', 'error');
            errorMessageDiv.textContent = 'Sorry, something went wrong. Please check the browser console and server logs.';
            chatWindow.appendChild(errorMessageDiv);
            chatWindow.scrollTop = chatWindow.scrollHeight;
        });
    }
});

