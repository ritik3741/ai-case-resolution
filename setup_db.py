import sqlite3

conn = sqlite3.connect("knowledge.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS case_knowledge (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    error_keyword TEXT,
    root_cause TEXT,
    fix_steps TEXT
)
""")

conn.commit()
conn.close()

print("Database setup completed.")
