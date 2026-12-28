from db import get_connection

conn = get_connection()

with conn.cursor() as cur:
    cur.execute("SELECT version();")
    row = cur.fetchone()
    print("Connected!", row[0])

conn.close()