import sqlite3

# Connect to SQLite database (creates file if not exists)
conn = sqlite3.connect("summary_state.db")
cur = conn.cursor()

# Create table to store last message ID
cur.execute("""
CREATE TABLE IF NOT EXISTS state (
    id INTEGER PRIMARY KEY,
    last_message_id INTEGER
)
""")

# Initialize with ID 0 if not exists
cur.execute("INSERT OR IGNORE INTO state (id, last_message_id) VALUES (1, 0)")
conn.commit()

def get_last_message_id():
    cur.execute("SELECT last_message_id FROM state WHERE id = 1")
    return cur.fetchone()[0]

def set_last_message_id(message_id: int):
    cur.execute("UPDATE state SET last_message_id = ? WHERE id = 1", (message_id,))
    conn.commit()
