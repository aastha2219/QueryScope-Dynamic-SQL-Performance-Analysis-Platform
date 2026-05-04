from db import get_connection

try:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100),
        created_at DATE,
        status VARCHAR(20)
    );
    """)
    cur.execute("SELECT COUNT(*) FROM users;")
    count = cur.fetchone()[0]
    if count == 0:
        cur.execute("""
        INSERT INTO users (name, created_at, status)
        SELECT
            'User ' || generate_series,
            CURRENT_DATE - (random() * 1000)::int,
            CASE
                WHEN random() > 0.5 THEN 'active'
                ELSE 'inactive'
            END
        FROM generate_series(1, 50000);
        """)
    conn.commit()
    cur.close()
    conn.close()
    print("Table created and populated.")
except Exception as e:
    print(f"Failed: {e}")
