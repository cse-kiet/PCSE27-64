import os
import sqlite3

from ai_generate import ask_memory
from ai_memory import get_memory


DEMO_QUESTIONS = [
    "What did I learn about searching algorithms?",
    "What Python-related learning did I do?",
    "What work did I do on my AI Memory Reconstruction project?",
    "What DBMS-related activities did I complete?",
]


def print_stage(number, title):
    print("\n" + "=" * 72)
    print(f"STEP {number}: {title}")
    print("=" * 72)


def main():
    print_stage(1, "DATABASE")
    data = get_memory()
    print(f"Stored memory records: {len(data)}")
    print("Database: mydatabase.db")
    print("Table: Yourmemory")

    print_stage(2, "SEMANTIC RETRIEVAL")
    print("Embedding model: all-MiniLM-L6-v2")
    print("Method: cosine similarity")
    print("Top-K: 3")

    print_stage(3, "AI GENERATION")
    print("LLM provider: Groq")
    print("Model: openai/gpt-oss-120b")
    print("API key loaded:", bool(os.getenv("GROQ_API_KEY")))

    print_stage(4, "LIVE DEMONSTRATION")
    print("The following questions will be sent through the full pipeline.")

    for i, question in enumerate(DEMO_QUESTIONS, 1):
        print(f"\n[{i}] QUESTION: {question}")
        result = ask_memory(question)
        print(f"SOURCE: {result.get('source')}")
        print(f"RETRIEVED: {result.get('retrieved_memories', 0)}")
        print("ANSWER:")
        print(result.get("answer"))

    print_stage(5, "END-TO-END FLOW")
    print("User Question")
    print("      ↓")
    print("FastAPI / ask_memory")
    print("      ↓")
    print("Semantic Search")
    print("      ↓")
    print("SQLite Memory")
    print("      ↓")
    print("Top 3 Relevant Memories")
    print("      ↓")
    print("Groq LLM")
    print("      ↓")
    print("Reconstructed Answer")


if __name__ == "__main__":
    main()
