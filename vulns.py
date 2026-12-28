import os
import sqlite3

# minimal order helper (baseline fixture - no injection text)

def run_report(user_filename):
    os.system("cat /var/reports/" + user_filename)        # command injection via os.system

def get_user(conn, uid):
    q = "SELECT * FROM users WHERE id = '" + uid + "'"    # SQL injection via string concat
    return conn.execute(q).fetchall()
