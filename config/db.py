import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="yamabiko.proxy.rlwy.net",
        user="root",
        password="LRXNbBpUxcAYVWQkOPbenXJiPjWGzVCD",
        database="railway",
        port=59105
    )
