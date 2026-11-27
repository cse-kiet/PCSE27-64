import sqlite3

import json
with open('sample_memory_data.json', 'r') as file:
    data = json.load(file)

conn = sqlite3.connect("mydatabase.db")

cur = conn.cursor()
cur.execute('''
CREATE TABLE IF NOT EXISTS Yourmemory(
id INTEGER PRIMARY KEY AUTOINCREMENT,
date  TEXT NOT NULL,
time TEXT,
source TEXT,
activity TEXT,
category TEXT,
content TEXT,
tags TEXT

)
''')
I = '''INSERT INTO Yourmemory(date, time, source, activity, category, content,tags) values(?,?,?,?,?,?,?)

'''

for item in  data:
    tag = ",".join(item["tags"])
    cur.execute(I,(item["date"], item["time"], item["source"],item["activity"],item["category"], item["content"],tag ))
conn.commit()
conn.close()



