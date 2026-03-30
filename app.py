from flask import Flask, json, render_template, request, jsonify
import requests
chat_history = []

app = Flask(__name__)
api_key = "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"
url = "https://api.groq.com/openai/v1/chat/completions"

def chat_with_john_AI(user_input):
    global chat_history

    headers = {
        "authorization": f"Bearer {api_key}",
        "content-Type": "application/json"
    }

    # ✅ add user message to memory
    chat_history.append({
        "role": "user",
        "content": user_input
    })

    data = {
        "model": "openai/gpt-oss-20b",
        "messages": [
            {
                "role": "system",
                "content": "You are John, a helpful and friendly assistant."
            },
            *chat_history   # ✅ THIS IS THE MAGIC (memory)
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        bot_reply = response.json()["choices"][0]["message"]["content"]

        # ✅ save bot reply to memory
        chat_history.append({
            "role": "assistant",
            "content": bot_reply
        })

        return bot_reply
    else:
        return f"Error: {response.status_code}"
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]
    reply = chat_with_john_AI(user_input)
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
    # app.run(debug=True)



# i can use this if the one am using is not working

# from flask import Flask, json, render_template, request, jsonify
# import requests
# chat_history = []


# app = Flask(__name__)

API_KEY = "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"
# url = "https://api.groq.com/openai/v1/chat/completions"


# def chat_with_john_AI(user_input):
    

#     headers = {
#         "authorization": f"Bearer {api_key}",
#         "content-Type": "application/json"
#     }

#     data = {
#         "model": "openai/gpt-oss-20b",
#         "messages": [
#             {
#                 "role": "system",
#                 "content": "You are John, a helpful and friendly assistant who loves to provide useful information."
#             },
#             {
#                 "role": "user",
#                 "content": user_input
#             }
#         ]
#     }

#     response = requests.post(url, headers=headers, json=data)

#     if response.status_code == 200:
#         return response.json()["choices"][0]["message"]["content"]
#     else:
#         return f"Error: {response.status_code}"


# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/chat", methods=["POST"])
# def chat():
#     user_input = request.json["message"]
#     reply = chat_with_john_AI(user_input)
#     return jsonify({"reply": reply})


# if __name__ == "__main__":
#     app.run(debug=True)











































# * Reset some defaults */

# * {
#     box-sizing: border-box;
#     margin: 0;
#     padding: 0;
# }

# /* Body styling */
# body {
#     font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
#     background: linear-gradient(135deg, #74ebd5 0%, #ACB6E5 100%);
#     display: flex;
#     justify-content: center;
#     align-items: center;
#     height: 100vh;
# }

# /* Chat container */
# .chat-container {
#     background-color: #fff;
#     width: 400px;
#     max-width: 95%;
#     border-radius: 20px;
#     box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
#     display: flex;
#     flex-direction: column;
#     overflow: hidden;
#     transition: all 0.3s ease;
# }

# /* Messages area */
# .messages {
#     padding: 20px;
#     flex-grow: 1;
#     overflow-y: auto;
#     display: flex;
#     flex-direction: column;
#     gap: 12px;
#     scroll-behavior: smooth;
# }

# /* Individual messages */
# .message {
#     padding: 12px 18px;
#     border-radius: 25px;
#     max-width: 75%;
#     word-wrap: break-word;
#     opacity: 0;
#     transform: translateY(10px);
#     animation: fadeInUp 0.3s forwards;
# }

# /* User messages */
# .message.user {
#     background-color: #007bff;
#     color: #fff;
#     align-self: flex-end;
#     border-bottom-right-radius: 0;
# }

# /* Bot messages */
# .message.bot {
#     background-color: #f1f1f1;
#     color: #333;
#     align-self: flex-start;
#     border-bottom-left-radius: 0;
# }

# /* Input area */
# .input-area {
#     display: flex;
#     border-top: 1px solid #eee;
#     padding: 10px;
#     position: relative;
# }

# /* Input field */
# .input-area input {
#     flex-grow: 1;
#     padding: 12px 15px;
#     border-radius: 25px;
#     border: 1px solid #ccc;
#     outline: none;
#     font-size: 16px;
#     transition: all 0.2s ease;
# }

# .input-area input:focus {
#     border-color: #007bff;
# }

# /* Floating send button */
# .input-area button {
#     position: absolute;
#     right: 15px;
#     top: 50%;
#     transform: translateY(-50%);
#     background-color: #007bff;
#     border: none;
#     color: #fff;
#     padding: 10px 16px;
#     border-radius: 50%;
#     cursor: pointer;
#     font-size: 18px;
#     box-shadow: 0 5px 10px rgba(0,0,0,0.15);
#     transition: all 0.2s ease;
# }

# .input-area button:hover {
#     background-color: #0056b3;
#     transform: translateY(-50%) scale(1.1);
# }

# /* Animation for messages */
# @keyframes fadeInUp {
#     0% {
#         opacity: 0;
#         transform: translateY(10px);
#     }
#     100% {
#         opacity: 1;
#         transform: translateY(0);
#     }
# }










# <!DTYPE html>OC
# <html lang="en">
# <head>
# <meta charset="UTF-8">
# <meta name="viewport" content="width=device-width, initial-scale=1.0">
# <title>John AI Chat</title>
# <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
# </head>

# <body>

# <div class="chat-container">
#     <div class="messages" id="messages"></div>

#     <div class="input-area">
#         <input type="text" id="userInput" placeholder="Type a message..." onkeydown="if(event.key==='Enter'){sendMessage()}">
#         <button onclick="sendMessage()">➤</button>
#     </div>
# </div>

# <script>

# async function sendMessage() {

#     const input = document.getElementById("userInput");
#     const message = input.value.trim();
#     if (!message) return;

#     const messagesDiv = document.getElementById("messages");

#     // show user message
#     const userMsgDiv = document.createElement("div");
#     userMsgDiv.className = "message user";
#     userMsgDiv.textContent = message;
#     messagesDiv.appendChild(userMsgDiv);

#     input.value = "";

#     const response = await fetch("/chat", {
#         method: "POST",
#         headers: {"Content-Type": "application/json"},
#         body: JSON.stringify({message})
#     });

#     const data = await response.json();

#     // show bot message
#     const botMsgDiv = document.createElement("div");
#     botMsgDiv.className = "message bot";
#     botMsgDiv.textContent = data.reply;
#     messagesDiv.appendChild(botMsgDiv);

#     messagesDiv.scrollTop = messagesDiv.scrollHeight;
# }

# </script>

# </body>
# </html>











# from flask import Flask, json, render_template, request, jsonify
# import requests
# chat_history = []


# app = Flask(__name__)

API_KEY = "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"
url = "https://api.groq.com/openai/v1/chat/completions"


# def chat_with_john_AI(user_input):
    

#     headers = {
#         "authorization": f"Bearer {api_key}",
#         "content-Type": "application/json"
#     }

#     data = {
#         "model": "openai/gpt-oss-20b",
#         "messages": [
#             {
#                 "role": "system",
#                 "content": "You are John, a helpful and friendly assistant who loves to provide useful information."
#             },
#             {
#                 "role": "user",
#                 "content": user_input
#             }
#         ]
#     }

#     response = requests.post(url, headers=headers, json=data)

#     if response.status_code == 200:
#         return response.json()["choices"][0]["message"]["content"]
#     else:
#         return f"Error: {response.status_code}"


# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/chat", methods=["POST"])
# def chat():
#     user_input = request.json["message"]
#     reply = chat_with_john_AI(user_input)
#     return jsonify({"reply": reply})


# if __name__ == "__main__":
#     app.run(debug=True)








# from flask import Flask, render_template, request, jsonify
# import requests
# import json
# import os

# app = Flask(__name__)

# api_key = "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"
# url = "https://api.groq.com/openai/v1/chat/completions"

# # =========================
# # LOAD CHAT HISTORY
# # =========================
# if os.path.exists("chat_history.json"):
#     with open("chat_history.json", "r") as f:
#         chat_history = json.load(f)
# else:
#     chat_history = []

# # =========================
# # SAVE CHAT HISTORY
# # =========================
# def save_chat():
#     with open("chat_history.json", "w") as f:
#         json.dump(chat_history, f)

# # =========================
# # AI FUNCTION WITH MEMORY
# # =========================
# def chat_with_john_AI(user_input):

#     # Save user message
#     chat_history.append({
#         "role": "user",
#         "content": user_input
#     })

#     headers = {
#         "authorization": f"Bearer {api_key}",
#         "content-Type": "application/json"
#     }

#     data = {
#         "model": "openai/gpt-oss-20b",
#         "messages": [
#             {
#                 "role": "system",
#                 "content": "You are John, a helpful and friendly assistant."
#             }
#         ] + chat_history   # 🔥 include memory
#     }

#     response = requests.post(url, headers=headers, json=data)

#     if response.status_code == 200:
#         reply = response.json()["choices"][0]["message"]["content"]

#         # Save AI reply
#         chat_history.append({
#             "role": "assistant",
#             "content": reply
#         })

#         # Save to file
#         save_chat()

#         return reply
#     else:
#         return f"Error: {response.status_code}"

# # =========================
# # ROUTES
# # =========================
# @app.route("/")
# def home():
#     return render_template("index.html")

# @app.route("/chat", methods=["POST"])
# def chat():
#     user_input = request.json["message"]
#     reply = chat_with_john_AI(user_input)
#     return jsonify({"reply": reply})

# # =========================
# # RUN APP
# # =========================
# if __name__ == "__main__":
#     app.run(debug=True)




# from flask import Flask, render_template, request, jsonify
# import requests
# import json
# import os
# import uuid

# app = Flask(__name__)

# api_key = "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"
# url = "https://api.groq.com/openai/v1/chat/completions"

# CHAT_FOLDER = "chats"

# # Create chats folder if not exists
# if not os.path.exists(CHAT_FOLDER):
#     os.makedirs(CHAT_FOLDER)

# # Load chat
# def load_chat(chat_id):
#     path = os.path.join(CHAT_FOLDER, f"{chat_id}.json")
#     if os.path.exists(path):
#         with open(path, "r") as f:
#             return json.load(f)
#     return []

# # Save chat
# def save_chat(chat_id, history):
#     path = os.path.join(CHAT_FOLDER, f"{chat_id}.json")
#     with open(path, "w") as f:
#         json.dump(history, f)

# # AI function
# def chat_with_john_AI(user_input, chat_id):

#     history = load_chat(chat_id)

#     history.append({"role": "user", "content": user_input})

#     headers = {
#         "authorization": f"Bearer {api_key}",
#         "content-Type": "application/json"
#     }

#     data = {
#         "model": "openai/gpt-oss-20b",
#         "messages": [
#             {"role": "system", "content": "You are John, a helpful assistant."}
#         ] + history
#     }

#     response = requests.post(url, headers=headers, json=data)

#     if response.status_code == 200:
#         reply = response.json()["choices"][0]["message"]["content"]

#         history.append({"role": "assistant", "content": reply})

#         save_chat(chat_id, history)

#         return reply
#     else:
#         return "Error"

# # Routes
# @app.route("/")
# def home():
#     return render_template("index.html")

# @app.route("/new_chat")
# def new_chat():
#     chat_id = str(uuid.uuid4())
#     return jsonify({"chat_id": chat_id})

# @app.route("/chat", methods=["POST"])
# def chat():
#     data = request.json
#     message = data["message"]
#     chat_id = data["chat_id"]

#     reply = chat_with_john_AI(message, chat_id)
#     return jsonify({"reply": reply})

# if __name__ == "__main__":
#     app.run(debug=True)