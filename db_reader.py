import sqlite3

def fetch_knowledge(issue):
    conn = sqlite3.connect("knowledge.db")
    cursor = conn.cursor()

    for row in cursor.execute("SELECT error_keyword, root_cause, fix_steps FROM case_knowledge"):
        if row[0] in issue.lower():
            conn.close()
            return row

    conn.close()
    return None
