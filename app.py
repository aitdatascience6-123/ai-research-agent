
from threading import Thread
from flask import Flask, render_template, request, jsonify
import traceback

from research import conduct_research
from answer import create_final_answer
from llm import generate_answer
from voice import speak_answer

app = Flask(__name__)

# Maximum recent conversation messages sent to Gemini
MAX_CONTEXT_MESSAGES = 20


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    print("\n========== NOVA AI REQUEST ==========", flush=True)

    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "answer": "Invalid request. Please send JSON."
            }), 400

        question = str(data.get("message", "")).strip()

        # Conversation history of THIS chat only
        messages = data.get("messages", [])

        if not question:
            return jsonify({
                "answer": "Please enter a message."
            }), 400

        if not isinstance(messages, list):
            messages = []

        # Keep only the latest 20 messages
        messages = messages[-MAX_CONTEXT_MESSAGES:]

        # Build conversation context
        conversation_context = ""

        for item in messages:

            if not isinstance(item, dict):
                continue

            role = item.get("role", "")
            content = str(item.get("content", "")).strip()

            if role not in ["user", "assistant"] or not content:
                continue

            speaker = "User" if role == "user" else "Nova AI"

            conversation_context += (
                f"\n{speaker}: {content}\n"
            )

        print("USER MESSAGE:", question, flush=True)
        print("CONTEXT MESSAGES:", len(messages), flush=True)

        deep_words = [
            "deep search",
            "deep research",
            "detailed research",
            "research this",
            "search the internet",
            "internet par search",
            "internet par research"
        ]

        is_deep_research = any(
            word in question.lower()
            for word in deep_words
        )

        if is_deep_research:

            print("STARTING DEEP RESEARCH...", flush=True)

            research_question = f"""
Previous conversation:
{conversation_context}

Current user request:
{question}

Use the previous conversation only to understand the user's
context and requirements. Research the current request.
"""

            research_data = conduct_research(research_question)

            answer = create_final_answer(
                research_question,
                research_data
            )

        else:

            print("SENDING CONTEXT TO GEMINI...", flush=True)

            prompt = f"""
You are Nova AI, a helpful and intelligent AI assistant.

Important instructions:
1. Answer clearly and naturally.
2. Remember and use the conversation history below.
3. Understand follow-up questions using previous messages.
4. Do not mix information from different conversations.
5. If the user refers to something discussed earlier,
   use the available conversation context.
6. If you do not know something, say so honestly.

Conversation history:
{conversation_context}

Current user question:
{question}

Write your answer now.
"""

            answer = generate_answer(prompt)

        if not answer:
            answer = "Sorry, I could not generate an answer."

        # Speak answer in background
        Thread(
            target=speak_answer,
            args=(answer,),
            daemon=True
        ).start()

        print("NOVA AI RESPONSE COMPLETED", flush=True)

        return jsonify({
            "answer": answer
        })

    except Exception as error:

        print("\n========== NOVA AI ERROR ==========", flush=True)
        print(str(error), flush=True)
        traceback.print_exc()

        return jsonify({
            "answer": "Backend error: " + str(error)
        }), 500


if __name__ == "__main__":

    print("Starting Nova AI...", flush=True)

    app.run(
        debug=True,
        use_reloader=False
    )
