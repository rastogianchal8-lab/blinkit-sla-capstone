import sqlite3, sys

sql = open(sys.argv[1], encoding="utf-8").read()
conn = sqlite3.connect("blinkit_sla.db")
cur = conn.cursor()
for stmt in sql.split(";"):
    s = stmt.strip()
    if not "".join(l for l in s.splitlines() if not l.strip().startswith("--")).strip():
        continue
    cur.execute(s)
    print("\n" + " | ".join(d[0] for d in cur.description))
    rows = cur.fetchall()
    for r in rows[:40]:
        print(" | ".join(str(x) for x in r))
    if len(rows) > 40:
        print(f"... {len(rows)} rows in total")