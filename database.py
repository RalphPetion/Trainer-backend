import sqlite3
#opens database and creates if it does not yet exist 
conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()#cursor is used to execute sql commands


#table for user metrics
cursor.execute("""CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
height REAL,
weight REAL,
age INTEGER)
"""
)
#saves database changes to database.db file
conn.commit()

#table for goal details
cursor.execute("""
CREATE TABLE IF NOT EXISTS GoalGetails (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    prioritized_muscles TEXT, 
    target_fat_loss REAL,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
""")
conn.commit()