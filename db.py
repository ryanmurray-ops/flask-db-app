import psycopg
from config import DB_CONFIG


def get_db_connection():
    return psycopg.connect(**DB_CONFIG)

def get_coins():
    con = get_db_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM coins.coins")
    return cur.fetchall()