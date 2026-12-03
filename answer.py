
from llm import generate_answer


def create_final_answer(question, research_data):

    prompt = f"""
You are an expert AI research assistant.

User Question:
{question}

Research Information:
{research_data}

Instructions:
1. Read all research information carefully.
2. Analyze the information.
3. Write a detailed and easy-to-understand answer.
4. Use headings and examples where useful.
5. Do not invent facts.
6. Include source website links in your answer.
7. If information is missing, mention it honestly.

Write the final answer now.
"""

    answer = generate_answer(prompt)

    return answer
