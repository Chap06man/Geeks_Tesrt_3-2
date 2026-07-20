from db.database import get_db
from db.queries import *

def add_task(user_id, task_name):
    conn = get_db()
    conn.execute(INSERT_TASK, (user_id, task_name))
    conn.commit()
    conn.close()

def get_tasks(telegram_id):
    conn = get_db()
    rows = conn.execute(GET_USER_TASKS, (telegram_id,)).fetchall()
    conn.close()
    return [dict(r) for r in rows]

def update_task(task_id, user_id):
    conn = get_db()
    conn.execute(UPDATE_TASK_DONE, (task_id, user_id))
    conn.commit()
    conn.close()

def delete_task(task_id, user_id):
    conn = get_db()
    conn.execute(DELETE_TASK, (task_id, user_id))
    conn.commit()
    conn.close()

def get_stats(user_id):
    conn = get_db()
    rows = conn.execute(GET_STATS, (user_id,)).fetchall()
    conn.close()
    return [dict(r) for r in rows]