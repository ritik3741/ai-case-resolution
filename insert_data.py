import sqlite3

conn = sqlite3.connect("knowledge.db")
cursor = conn.cursor()

data = [
    (
        "nullpointerexception",
        "Object reference is null",
        "Initialize the object and add null checks"
    ),
    (
        "indexoutofbounds",
        "Accessing array outside its size",
        "Check array length before accessing"
    )
]

cursor.executemany(
    "INSERT INTO case_knowledge (error_keyword, root_cause, fix_steps) VALUES (?, ?, ?)",
    data
)

conn.commit()
conn.close()

print("Sample knowledge inserted.")
