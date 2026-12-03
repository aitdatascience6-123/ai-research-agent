
from flask import Flask, render_template, request, jsonify
from research import conduct_research
from answer import create_final_answer
from llm import generate_answer

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    question = request.json["message"]

    deep_words = [
        "deep search",
        "deep research",
        "detailed research",
        "research this",
        "search the internet"
    ]

    if any(word in question.lower() for word in deep_words):
        research_data = conduct_research(question)
        answer = create_final_answer(question, research_data)
    else:
        prompt = f"""
        Answer in maximum 3 short lines.
        Do not search the internet.
        User: {question}
        """
        answer = generate_answer(prompt)

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)
