
from research import conduct_research
from answer import create_final_answer
from voice import speak_answer
from llm import generate_answer

print("\n===== AI AGENT STARTED =====")

while True:
    question = input("\nYou: ")

    if question.lower().strip() == "exit":
        print("Agent stopped!")
        break

    if not question.strip():
        continue

    try:
        deep_words = [
            "deep search",
            "deep research",
            "detailed research",
            "research this",
            "search the internet",
            "internet par search"
        ]

        if any(word in question.lower() for word in deep_words):
            topic = question

            print("\nDeep searching the internet...")
            research_data = conduct_research(topic)

            print("\nAnalyzing research...")
            final_answer = create_final_answer(
                topic, research_data
            )

        else:
            print("\nSimple answer mode...")
            prompt = f"""
            Answer the user's message in maximum 3 short lines.
            Do not search the internet.
            Be friendly and simple.

            User: {question}
            """
            final_answer = generate_answer(prompt)

        print("\nAI Agent:", final_answer)

        speak_answer(final_answer)

    except Exception as e:
        print("Error:", e)
