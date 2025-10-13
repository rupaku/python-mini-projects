import sqlite3

DB_NAME = "database.db"

def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''
            create TABLE if not exists urls(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   original_url TEXT NOT NULL,
                   short_code TEXT UNIQUE NOT NULL,
                   visit_count INTEGER DEFAULT 0)''')


def insert_url(original_url, short_code):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''
            INSERT INTO urls (original_url, short_code) values (?,?)''', (original_url, short_code))
        
def get_url(short_code):
    with sqlite3.connect(DB_NAME) as conn:
        curr = conn.execute('''
        select * from urls where short_code=?''', (short_code,))
        return curr.fetchone
    
def increment_visit_count(short_code):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''
            update urls set visit_count = visit_count + 1 where short_code=?''', (short_code, ))
        
def get_all_urls():
    with sqlite3.connect(DB_NAME) as conn:
        curr = conn.execute('''
        select original_url, short_code, visit_count from urls order by id desc''')
        return curr.fetchall
    
def delete_url_by_code(short_code):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''
            delete from urls where short_code=?''', (short_code, ))