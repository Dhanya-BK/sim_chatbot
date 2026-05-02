import ollama

# Load context
with open("data.txt", "r") as f:
    context = f.read()

def get_answer(question):             
    messages = [
        {
            "role": "system",
            "content": f"""
You are a smart college FAQ assistant.

Instructions:
- Answer the user's question clearly and naturally.
- If the answer is found in the given context, use it.
- If not, answer using your general knowledge.
- Do NOT mention whether the answer came from context or knowledge.
- Do NOT explain your reasoning.
- Just give the final answer in a simple and clear way.

Context:
{context}
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    response = ollama.chat(
        model='llama3',
        messages=messages
    )

    return response['message']['content']