from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

API_KEY = "AIzaSyAYiZ_vp_qxau_Yg9JsYbSutETVAi1FVGo"

chat_history = []

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()
    user_message = data.get("message")

    chat_history.append({"role": "user", "content": user_message})

    try:

        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

        conversation = ""

        for msg in chat_history:
            conversation += f"{msg['role']} : {msg['content']}\n"

        payload = {
            "contents":[
                {
                    "parts":[
                        {
                            "text": f"You are a medical assistant. Answer medical questions only.\n{conversation}"
                        }
                    ]
                }
            ]
        }

        headers = {"Content-Type": "application/json"}

        response = requests.post(url, json=payload, headers=headers)

        result = response.json()

        bot_reply = result["candidates"][0]["content"]["parts"][0]["text"]

    except Exception as e:
        bot_reply = f"Error: {str(e)}"
        print(f"Error in chat endpoint: {str(e)}")

    chat_history.append({"role":"assistant","content":bot_reply})

    return jsonify({"reply": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)