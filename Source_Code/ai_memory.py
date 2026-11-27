import sqlite3
from pathlib import Path


# =========================================================
# Database Path
# =========================================================

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "mydatabase.db"


# =========================================================
# Get Memory From SQLite
# =========================================================

def get_memory():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            date,
            time,
            source,
            activity,
            category,
            content,
            tags
        FROM Yourmemory
        ORDER BY date, time
    """)

    data = cursor.fetchall()

    conn.close()

    return data


# =========================================================
# Convert Database Records Into Text
# =========================================================

def reconstruct_memory_data(data):

    memory_text = ""

    for item in data:

        date = item[0]
        time = item[1]
        source = item[2]
        activity = item[3]
        category = item[4]
        content = item[5]
        tags = item[6]

        memory_text += (
            f"On {date} at {time}, "
            f"I {activity.lower()}. "
            f"{content} "
            f"(Category: {category}, Tags: {tags})\n"
        )

    return memory_text


# =========================================================
# Test Only When Running This File Directly
# =========================================================

if __name__ == "__main__":

    data = get_memory()

    memory = reconstruct_memory_data(data)

    print("==============================")
    print("       STORED MEMORY")
    print("==============================")

    print(memory)