import time
from db import get_connection


def benchmark_query(query, db_config):
    """
    Benchmark SQL query execution time
    using user-provided database config
    """

    try:
        conn = get_connection(db_config)
        cur = conn.cursor()

        start = time.time()

        cur.execute(query)

        end = time.time()

        execution_time = round((end - start) * 1000, 2)

        cur.close()
        conn.close()

        return execution_time

    except Exception as e:
        return f"Error: {str(e)}"