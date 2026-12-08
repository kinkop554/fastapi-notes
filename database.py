import sqlite3

def get_connection():

    connection = sqlite3.connect("database.db")
    connection.row_factory = sqlite3.Row
    return connection

def get_db():
    connection = get_connection()
    try:
        yield connection
    finally:
        connection.close()
