# import sqlite3
# search = input("What do you want to search : ")
# con = sqlite3.connect("mydatabase.db")
# cur = con.cursor()
# cur.execute('''
# SELECT * FROM Yourmemory 
# WHERE date LIKE ? 
# OR time LIKE ? 
# OR source LIKE ?
# OR activity LIKE ?
# OR category LIKE ?
# OR content LIKE ?
# OR tags LIKE ?
# ORDER BY date,time

# ''', (f"%{search}%",f"%{search}%",f"%{search}%",f"%{search}%",f"%{search}%",f"%{search}%",f"%{search}%" ))
# data = cur.fetchall()
# if not data:
#     print("No data found")
# else:
#     for row in data:
#         print(row)
# con.commit()
# con.close()
from ai_memory import get_memory


def search_memory(query):

    data = get_memory()

    query_words = query.lower().split()

    results = []

    for item in data:

        date = item[0]
        time = item[1]
        source = item[2]
        activity = item[3]
        category = item[4]
        content = item[5]
        tags = item[6]

        searchable_text = (
            f"{date} {time} {source} {activity} "
            f"{category} {content} {tags}"
        ).lower()

        score = 0

        for word in query_words:

            if word in searchable_text:
                score += 1

        if score > 0:
            results.append((score, item))

    # Highest matching score first
    results.sort(reverse=True, key=lambda x: x[0])

    return [item for score, item in results]
if __name__ == "__main__":

    results = search_memory("binary search")

    for item in results:

        print(item)

