import sqlite3


def get_memory():

    con = sqlite3.connect("mydatabase.db")
    cur = con.cursor()

    cur.execute("""
    SELECT date, time, source, activity, category, content, tags
    FROM Yourmemory
    ORDER BY date, time
    """)

    data = cur.fetchall()

    con.close()

    return data


def reconstruct_memory(data):

    groups = {}

    for item in data:

        date, time, source, activity, category, content, tags = item

        tag_list = tags.split(",")

        for tag in tag_list:

            tag = tag.strip()

            if tag not in groups:
                groups[tag] = []

            groups[tag].append(item)

    return groups


data = get_memory()

groups = reconstruct_memory(data)

for tag, items in groups.items():

    print("\n================================")
    print("Topic:", tag)
    print("================================")

    for item in items:

        date, time, source, activity, category, content, tags = item

        print(f"{date} | {activity} | {content}")