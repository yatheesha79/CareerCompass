import sqlite3


conn = sqlite3.connect("careercompass.db")

cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS progress(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER,

    skill_name TEXT,

    status TEXT

)
""")


conn.commit()

conn.close()


print("Progress table created successfully")