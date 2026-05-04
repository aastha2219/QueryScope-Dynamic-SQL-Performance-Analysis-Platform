import psycopg2


def get_connection(db_config):
    """
    Create dynamic PostgreSQL connection
    using user-provided configuration
    """

    try:
        conn = psycopg2.connect(
            host=db_config["host"],
            database=db_config["database"],
            user=db_config["user"],
            password=db_config["password"],
            port=db_config["port"]
        )

        return conn

    except Exception as e:
        raise Exception(f"Database connection failed: {str(e)}")