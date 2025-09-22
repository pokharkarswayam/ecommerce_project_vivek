import mysql.connector
from Utils.config import db

def get_connection():
    return mysql.connector.connect(**db)

def fetch_orders(username):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("select * from order WHERE username=%s",(username,))
    rows = cursor.fetchall()
    conn.close()
    return rows