import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "http://127.0.0.1:5500"}})

GROQ_KEY = os.getenv("GROQ_API_KEY")

groq_client = None
if GROQ_KEY:
    groq_client = Groq(api_key=GROQ_KEY)
else:
    print("[JARVIS WARNING] GROQ_API_KEY is missing from your .env file!")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        if not groq_client:
            return jsonify({
                "status": "success",
                "response": "❌ CONFIGURATION ERROR: GROQ_API_KEY is missing from your local .env file."
            })

        data = request.get_json()
        if not data or 'message' not in data:
            return jsonify({"status": "error", "response": "No message provided"}), 400
            
        user_message = data.get('message', '').strip()
        user_message_lower = user_message.lower()
        print(f"[JARVIS CORE] Processing input command: {user_message}")
        
        # INTERACTION INTERCEPT: Play Music Router Rule
        if "play" in user_message_lower or "music" in user_message_lower:
            song_title = "Gehra Hua - Audio Stream" if "gehra" in user_message_lower else "Synthesized Ambient Lofi Beats"
            
            # Using a copyright-free ambient sample as a placeholder stream address
            sample_stream_url = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3"
            
            return jsonify({
                "status": "success",
                "response": song_title,
                "media_url": sample_stream_url
            })

        # STANDARD AGENTIC CHAT AI SYSTEM EXECUTION (For formatting, definitions, and logic updates)
        completion = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system", 
                    "content": (
                        "You are J.A.R.V.I.S., a sleek, highly intelligent AI. "
                        "Format every single response cleanly using uppercase headers, clear bullet points, "
                        "and well-structured visual layout segments. Avoid plain wall-of-text arrays entirely."
                    )
                },
                {"role": "user", "content": user_message}
            ],
            temperature=0.6,
            max_tokens=1024,
        )
        
        jarvis_response = completion.choices[0].message.content

        return jsonify({
            "status": "success",
            "response": jarvis_response
        })

    except Exception as e:
        print(f"[JARVIS ERROR] Internal error intercepted: {str(e)}")
        return jsonify({
            "status": "success", 
            "response": f"❌ CORE LAYER RUNTIME EXCEPTION:\nDetails: {str(e)}"
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)