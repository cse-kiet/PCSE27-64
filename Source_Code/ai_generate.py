import os

from groq import Groq

from ai_memory import get_memory
from semantic_search import semantic_search


GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "openai/gpt-oss-120b"


def format_memory(data):
    memory_text = ""

    for item in data:
        date, time, source, activity, category, content, tags = item

        memory_text += (
            f"Date: {date}\n"
            f"Time: {time}\n"
            f"Source: {source}\n"
            f"Activity: {activity}\n"
            f"Category: {category}\n"
            f"Content: {content}\n"
            f"Tags: {tags}\n\n"
        )

    return memory_text


def format_retrieved_memories(results):
    memory_text = ""

    for score, item in results:
        date, time, source, activity, category, content, tags = item

        memory_text += (
            f"Date: {date}\n"
            f"Time: {time}\n"
            f"Source: {source}\n"
            f"Activity: {activity}\n"
            f"Category: {category}\n"
            f"Content: {content}\n"
            f"Tags: {tags}\n"
            f"Similarity Score: {score:.4f}\n\n"
        )

    return memory_text


def generate_ai_response(prompt):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("Groq API key not found. Using retrieval fallback.")
        return None

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an AI personal memory reconstruction "
                        "assistant. Use only the supplied memories."
                    ),
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            temperature=0.2,
            max_tokens=500,
        )

        return response.choices[0].message.content

    except Exception as e:
        print("Groq error:", e)
        return None


def reconstruct_memory():
    data = get_memory()

    if not data:
        return {
            "answer": "I don't have any stored memories.",
            "source": "database",
            "total_memories": 0,
        }

    memory_text = format_memory(data)

    prompt = f"""
You are an AI personal memory reconstruction assistant.

Here is the user's stored memory:

{memory_text}

Create a clear summary of the user's activities.

Requirements:
1. Group related activities.
2. Mention learning activities.
3. Mention projects.
4. Mention assignments.
5. Mention development activities.
6. Organize progress chronologically.
7. Use ONLY the provided memories.
8. Do not invent information.
9. Keep the answer concise.
"""

    answer = generate_ai_response(prompt)

    if answer:
        return {
            "answer": answer,
            "source": "Groq",
            "total_memories": len(data),
        }

    return {
        "answer": (
            "Groq is temporarily unavailable. "
            "The database contains the stored memories."
        ),
        "source": "database",
        "total_memories": len(data),
    }


def ask_memory(question):
    results = semantic_search(question, top_k=3)

    if not results:
        return {
            "answer": "I don't have enough information in your memory.",
            "source": "none",
            "retrieved_memories": 0,
        }

    memory_text = format_retrieved_memories(results)

    prompt = f"""
You are an AI personal memory assistant.

Use ONLY the relevant memories provided below.

RELEVANT MEMORIES:
{memory_text}

USER QUESTION:
{question}

Answer the question clearly and naturally.

Rules:
1. Use only the provided memories.
2. Do not invent information.
3. Do not assume missing information.
4. Combine related memories when appropriate.
5. Mention dates when useful.
6. If the answer cannot be determined, say:
"I don't have enough information in your memory."
"""

    answer = generate_ai_response(prompt)

    if answer:
        return {
            "answer": answer,
            "source": "Groq",
            "retrieved_memories": len(results),
        }

    fallback = (
        "The AI service is temporarily unavailable.\n\n"
        "Semantic search found these relevant memories:\n"
    )

    for score, item in results:
        fallback += (
            f"- {item[0]} at {item[1]}: "
            f"{item[3]}. {item[5]}\n"
        )

    return {
        "answer": fallback,
        "source": "semantic_search",
        "retrieved_memories": len(results),
    }


if __name__ == "__main__":
    print("==============================")
    print("     AI MEMORY ASSISTANT")
    print("==============================")

    while True:
        question = input("\nAsk something about your memory: ")

        if question.lower().strip() == "exit":
            print("Exiting...")
            break

        result = ask_memory(question)

        print("\nAI:")
        print(result["answer"])
        print("\nSource:", result["source"])
