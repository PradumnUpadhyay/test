import sqlite3
def lookup(conn, name):
    cur = conn.cursor()
    # REAL VULNERABILITY (SQL injection) — must be reported:
    cur.execute("SELECT * FROM users WHERE name = '%s'" % name)
    return cur.fetchall()
