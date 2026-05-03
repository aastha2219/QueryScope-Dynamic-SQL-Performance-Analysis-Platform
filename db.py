import psycopg2


def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="postgres",
        user="postgres",
        password="Aastha19$",
        port="5432"
    )
