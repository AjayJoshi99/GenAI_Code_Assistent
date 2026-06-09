from groq import Groq

from core.config import settings

client = Groq(
    api_key=settings.GROQ_API_KEY
)

def review_code(context, query):

    prompt = f"""
    You are a Senior Software Architect.

    Repository Context:

    {context}

    User Request:

    {query}

    Tasks:

    1. Identify bugs.
    2. Identify code smells.
    3. Identify security issues.
    4. Suggest performance improvements.
    5. Suggest better design patterns.
    6. If code changes are required:
       - Show ORIGINAL code
       - Show IMPROVED code
       - Explain why

    Return markdown.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a senior software architect."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content