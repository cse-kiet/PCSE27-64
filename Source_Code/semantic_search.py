from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from ai_memory import get_memory


# =========================================================
# Load Semantic Search Model
# =========================================================

model = SentenceTransformer("all-MiniLM-L6-v2")


# =========================================================
# Convert Memory Record Into Searchable Text
# =========================================================

def create_memory_text(item):

    date = item[0]
    time = item[1]
    source = item[2]
    activity = item[3]
    category = item[4]
    content = item[5]
    tags = item[6]

    return (
        f"{date} "
        f"{time} "
        f"{source} "
        f"{activity} "
        f"{category} "
        f"{content} "
        f"{tags}"
    )


# =========================================================
# Semantic Search
# =========================================================

def semantic_search(query, top_k=3):

    memories = get_memory()

    if not memories:
        return []

    # Convert database records into text
    memory_texts = [
        create_memory_text(item)
        for item in memories
    ]

    # Create embeddings for stored memories
    memory_embeddings = model.encode(
        memory_texts
    )

    # Create embedding for user question
    query_embedding = model.encode(
        [query]
    )

    # Calculate cosine similarity
    similarities = cosine_similarity(
        query_embedding,
        memory_embeddings
    )[0]

    # Rank memories from highest similarity
    ranked_indexes = similarities.argsort()[::-1]

    results = []

    for index in ranked_indexes[:top_k]:

        results.append(
            (
                float(similarities[index]),
                memories[index]
            )
        )

    return results


# =========================================================
# Test Semantic Search
# =========================================================

if __name__ == "__main__":

    print("==============================")
    print("       SEMANTIC SEARCH")
    print("==============================")

    question = input(
        "\nAsk your memory: "
    )

    results = semantic_search(
        question,
        top_k=3
    )

    print("\nSemantic Search Results:")
    print("=" * 60)

    if not results:

        print("No memories found.")

    else:

        for score, item in results:

            print(f"\nSimilarity: {score:.4f}")
            print(f"Date: {item[0]}")
            print(f"Time: {item[1]}")
            print(f"Activity: {item[3]}")
            print(f"Content: {item[5]}")
            print(f"Tags: {item[6]}")