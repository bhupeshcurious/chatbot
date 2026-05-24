from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

import os
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)
# Enable CORS so the HTML file can communicate with this Python server
CORS(app) 

# Your provided Gemini API Key
API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_URL = os.getenv("GEMINI_URL")

@app.route('/chat', methods=['POST'])
def chat():
    # 1. Get the user's message from the frontend request
    data = request.get_json()
    user_message = data.get('message', '')

    # 2. Replicate the headers from your curl command
    headers = {
        'Content-Type': 'application/json',
        'X-goog-api-key': API_KEY
    }
    
    # 3. Replicate the payload structure from your curl command
    payload = {
        "contents": [
            {
                "parts": [
                    {"text": user_message}
                ]
            }
        ]
    }

    try:
        # 4. Send the POST request to Gemini
        response = requests.post(GEMINI_URL, headers=headers, json=payload)
        response_data = response.json()
        
        # 5. Extract the actual text from Gemini's JSON response
        bot_reply = response_data['candidates'][0]['content']['parts'][0]['text']
        
        # 6. Send it back to the frontend
        return jsonify({'reply': bot_reply})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Run the server on port 5000
    PORT = os.getenv("FLASK_PORT")
    app.run(debug=True, port=PORT)