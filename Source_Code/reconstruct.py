import sqlite3
con = sqlite3.connect("mydatabase.db")
cur = con.cursor()
next_item = ""
group = {}
cur.execute('''
select date, time, source, activity, category, content,tags from Yourmemory
order by date, time

''')

data = cur.fetchall()

for item in data:
    date, time, source, activity, category, content,tags = item
    tag_list = tags.split(",")
    for tag in tag_list:
        tag  = tag.strip()
        if tag not in group:
            group[tag] = []
        group[tag].append(item)
        
for tag, items in group.items():

   
    memory_text = ""



    for item in items:
        date, time, source, activity, category, content,tags = item
        
        memory_text += f"\n Date : {date}\n Time : {time}\n Source : {source}\n Activity : {activity}\n Category : {category}\n Content : {content}\n Tags : {tags}\n"

    print("--------------------------------------------------------")
    print("Topic : ", tag , " :   ")
    print("----------------------------------------------------------")

    print(memory_text)
        
con.commit()
con.close()

