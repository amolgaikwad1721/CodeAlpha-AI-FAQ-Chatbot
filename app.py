from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

faq_data = {
    "what is ai": "AI stands for Artificial Intelligence. It enables machines to perform tasks that normally require human intelligence.",
    "what is python": "Python is a popular programming language used in web development, AI, machine learning and automation.",
    "what is machine learning": "Machine Learning is a branch of AI that allows computers to learn from data.",
    "what is data science": "Data Science is the process of collecting, analyzing and understanding data.",
    "what is flask": "Flask is a lightweight Python web framework used to build web applications.",
    "what is chatbot": "A chatbot is a software application that communicates with users through text or voice.",
    "what is deep learning": "Deep Learning is a part of Machine Learning that uses neural networks.",
    "what is html": "HTML stands for HyperText Markup Language. It is used to create web page structure.",
    "what is css": "CSS stands for Cascading Style Sheets. It is used to design and style web pages.",
    "what is internet": "The Internet is a global network that connects computers and allows information sharing."
}

def get_answer(question):
    question = question.lower().strip()

    if not question:
        return "Please enter a question."

    if "artificial intelligence" in question or question == "ai":
        return faq_data["what is ai"]

    if "machine learning" in question:
        return faq_data["what is machine learning"]

    for key, answer in faq_data.items():
        topic = key.replace("what is ", "")
        if key in question or topic in question:
            return answer

    return "Sorry, I don't have an answer for this question. Please try asking about AI, Python, Machine Learning, Flask or Chatbots."

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>CodeAlpha | AI FAQ Chatbot</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        * { box-sizing: border-box; }
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #081225;
            color: white;
        }
        .container {
            max-width: 850px;
            margin: 35px auto;
            padding: 20px;
        }
        .header {
            text-align: center;
            margin-bottom: 25px;
        }
        .header h1 { color: #38bdf8; }
        .header p { color: #aabbd0; }
        .chat-box {
            background: #111f36;
            border: 1px solid #263b59;
            border-radius: 15px;
            padding: 20px;
            min-height: 350px;
        }
        #messages {
            height: 300px;
            overflow-y: auto;
            padding: 5px;
        }
        .message {
            padding: 12px 15px;
            margin: 12px 0;
            border-radius: 12px;
            max-width: 85%;
            line-height: 1.5;
        }
        .user {
            background: #075985;
            margin-left: auto;
        }
        .bot {
            background: #263b59;
            margin-right: auto;
        }
        .input-area {
            display: flex;
            gap: 10px;
            margin-top: 15px;
        }
        input {
            flex: 1;
            padding: 14px;
            border: 1px solid #38516f;
            border-radius: 8px;
            background: #081225;
            color: white;
            outline: none;
        }
        button {
            padding: 13px 20px;
            border: none;
            border-radius: 8px;
            background: #0284c7;
            color: white;
            cursor: pointer;
            font-weight: bold;
        }
        button:hover { background: #0369a1; }
        .suggestions {
            margin-top: 20px;
            color: #aabbd0;
        }
        .suggestions button {
            margin: 5px 3px;
            padding: 9px 12px;
            background: #263b59;
            font-size: 12px;
        }
        footer {
            text-align: center;
            color: #8295ad;
            margin-top: 25px;
            font-size: 13px;
        }
    </style>
</head>
<body>
<div class="container">
    <div class="header">
        <h1>🤖 AI FAQ CHATBOT</h1>
        <p>CodeAlpha Artificial Intelligence Internship - Task 2</p>
    </div>

    <div class="chat-box">
        <div id="messages">
            <div class="message bot">
                Hello! Welcome to AI FAQ Chatbot.<br>
                Ask me a question about AI, Python, Machine Learning or Technology.
            </div>
        </div>

        <div class="input-area">
            <input id="question" type="text"
                   placeholder="Type your question here..."
                   onkeydown="if(event.key==='Enter') sendQuestion()">
            <button onclick="sendQuestion()">Send</button>
        </div>
    </div>

    <div class="suggestions">
        <b>Suggested Questions:</b><br>
        <button onclick="ask('What is AI?')">What is AI?</button>
        <button onclick="ask('What is Python?')">What is Python?</button>
        <button onclick="ask('What is Machine Learning?')">Machine Learning</button>
        <button onclick="ask('What is Flask?')">What is Flask?</button>
    </div>

    <footer>Developed for CodeAlpha AI Internship</footer>
</div>

<script>
function ask(text) {
    document.getElementById("question").value = text;
    sendQuestion();
}

async function sendQuestion() {
    const input = document.getElementById("question");
    const question = input.value.trim();

    if (!question) return;

    const messages = document.getElementById("messages");

    const userMessage = document.createElement("div");
    userMessage.className = "message user";
    userMessage.textContent = question;
    messages.appendChild(userMessage);

    input.value = "";

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({question: question})
        });

        const data = await response.json();

        const botMessage = document.createElement("div");
        botMessage.className = "message bot";
        botMessage.textContent = data.answer;
        messages.appendChild(botMessage);

    } catch (error) {
        const botMessage = document.createElement("div");
        botMessage.className = "message bot";
        botMessage.textContent = "Unable to connect. Please try again.";
        messages.appendChild(botMessage);
    }

    messages.scrollTop = messages.scrollHeight;
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/ask", methods=["POST"])
def ask_question():
    data = request.get_json(silent=True) or {}
    question = data.get("question", "")
    answer = get_answer(question)
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True, port=5001)