import time
from db import get_connection


def benchmark_query(query):
    """
    Execute query and measure execution time
    """

    conn = None
    cur = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        start = time.time()

        cur.execute(query)
        conn.commit()

        end = time.time()

        execution_time = round((end - start) * 1000, 2)

        return execution_time

    except Exception as e:
        return f"Error: {str(e)}"

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()
