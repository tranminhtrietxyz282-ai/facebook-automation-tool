import sqlite3

class Database:
    def __init__(self, db_name):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()

    def create_table(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY, data TEXT)''')
        self.connection.commit()

    def insert(self, data):
        self.cursor.execute('''INSERT INTO records (data) VALUES (?)''', (data,))
        self.connection.commit()

    def fetch(self):
        self.cursor.execute('''SELECT * FROM records''')
        return self.cursor.fetchall()

    def close(self):
        self.connection.close()
