from db.database import get_db
from db.queries import *

def add_user(telegram_id:int, username:str):
    conn = get_db()
    conn.execute(INSERT_USER, (telegram_id, username))
    conn.commit()
    conn.close()

def get_user(telegram_id:int):
    conn = get_db()
    row = conn.execute(SELECT_USER, (telegram_id,)).fetchone()
    conn.close()
    return dict(row) if row else None