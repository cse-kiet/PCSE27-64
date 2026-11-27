from semantic_search import semantic_search
import csv
import time


TEST_QUERIES = [
    ("binary search", ["binary search and time complexity", "binary search and solved 3 questions", "binary search interview questions"]),
    ("AI project", ["first version of AI Memory Reconstruction pipeline", "timeline and AI search"]),
    ("Python", ["Python API tutorial", "FastAPI development repository"]),
    ("DBMS", ["DBMS lecture", "DBMS assignment"]),
    ("assignment", ["DBMS assignment"]),
    ("FastAPI", ["FastAPI development repository"]),
    ("DSA", ["binary search and time complexity", "binary search and solved 3 questions", "binary search interview questions", "worked on DSA and AI Memory Reconstruction"]),
    ("college", ["DBMS lecture", "DBMS assignment"]),
    ("AI memory", ["first version of AI Memory Reconstruction pipeline", "timeline and AI search", "worked on DSA and AI Memory Reconstruction"]),
    ("project", ["first version of AI Memory Reconstruction pipeline", "timeline and AI search"]),
    ("binary search practice", ["binary search and time complexity", "binary search and solved 3 questions", "binary search interview questions"]),
    ("interview", ["binary search interview questions"]),
    ("Python API", ["Python API tutorial", "FastAPI development repository"]),
    ("DBMS assignment", ["DBMS lecture", "DBMS assignment"]),
    ("timeline search", ["timeline and AI search"]),
    ("GitHub", ["FastAPI development repository"]),
    ("weekly reflection", ["worked on DSA and AI Memory Reconstruction"]),
    ("learning DSA", ["binary search and time complexity", "binary search and solved 3 questions", "binary search interview questions", "worked on DSA and AI Memory Reconstruction"]),
    ("AI timeline", ["first version of AI Memory Reconstruction pipeline", "timeline and AI search"]),
    ("college DBMS", ["DBMS lecture", "DBMS assignment"]),
]


def record_text(item):
    return " ".join(str(v) for v in item).lower()


def expected_match(expected_text, retrieved_text):
    words = expected_text.lower().split()
    useful = [w for w in words if len(w) > 2]
    if not useful:
        return False
    return sum(w in retrieved_text for w in useful) / len(useful) >= 0.5


def main():
    rows = []
    total_p = total_r = total_f1 = total_time = 0.0

    print("=" * 72)
    print("SEMANTIC SEARCH EVALUATION")
    print("=" * 72)
    print("Top-K = 5")
    print()

    for number, (query, expected) in enumerate(TEST_QUERIES, 1):
        start = time.perf_counter()
        retrieved = semantic_search(query, top_k=5)
        elapsed_ms = (time.perf_counter() - start) * 1000

        retrieved_texts = [record_text(item) for _, item in retrieved]
        relevant = sum(
            1 for exp in expected
            if any(expected_match(exp, r) for r in retrieved_texts)
        )

        retrieved_count = len(retrieved)
        expected_count = len(expected)

        precision = relevant / retrieved_count if retrieved_count else 0
        recall = relevant / expected_count if expected_count else 0
        f1 = (2 * precision * recall / (precision + recall)) if precision + recall else 0

        total_p += precision
        total_r += recall
        total_f1 += f1
        total_time += elapsed_ms

        rows.append({
            "Query": query,
            "Expected Records": expected_count,
            "Retrieved Records": retrieved_count,
            "Relevant Retrieved": relevant,
            "Precision": round(precision * 100, 2),
            "Recall": round(recall * 100, 2),
            "F1 Score": round(f1 * 100, 2),
            "Time (ms)": round(elapsed_ms, 2),
        })

        print(f"Test {number:02d}: {query}")
        print(f"  Retrieved={retrieved_count}, Relevant={relevant}, "
              f"P={precision*100:.2f}%, R={recall*100:.2f}%, F1={f1*100:.2f}%")
        print(f"  Time={elapsed_ms:.2f} ms")

    n = len(TEST_QUERIES)
    avg_p = total_p / n * 100
    avg_r = total_r / n * 100
    avg_f1 = total_f1 / n * 100
    avg_time = total_time / n

    print("\n" + "=" * 72)
    print("FINAL RESULT")
    print("=" * 72)
    print(f"Average Precision : {avg_p:.2f}%")
    print(f"Average Recall    : {avg_r:.2f}%")
    print(f"Average F1 Score  : {avg_f1:.2f}%")
    print(f"Average Time      : {avg_time:.2f} ms")

    with open("semantic_retrieval_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print("\nSaved: semantic_retrieval_results.csv")


if __name__ == "__main__":
    main()
