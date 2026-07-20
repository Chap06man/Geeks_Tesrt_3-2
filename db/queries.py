#Таблицы
CREATE_USER_TABLE = """
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER NOT NULL UNIQIE,
        username TEXT  
    )
"""
CREATE_TASKS_TABLE = """
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        task_name TEXT NOT NULL,
        is_done INTEGER DEFAULT 0,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
"""
#Пользователи 
INSERT_USER = """
    INSERT OR IGNORE INTO users(telegram_id, username)
        VALUES(?, ?)
"""
SELECT_USER = """
    SELECT * FROM users
        WHERE telegram_id = ?
"""
#Задачи 
INSERT_TASK = """
    INSERT INTO tasks(user_id, task_name)
    VALUES(?, ?)
"""
GET_USER_TASKS = """
    SELECT tasks.id,
        tasks.task_name,
        tasks.is_done
    FROM tasks
    INNER JOIN users
    ON tasks.user_id = users.id
    WHERE users.telegram_id = ?
"""
UPDATE_TASK_DONE = """
    UPDATE tasks
    SET is_done = 1
    WHERE id = ? AND user_id = ?
"""
DELETE_TASK = """
    DELETE FROM tasks
    WHERE id = ? AND user_id = ?
"""
GET_STATS = """
    SELECT
        is_done,
        COUNT(*)
    FROM tasks
    WHERE user_id = ?
    GROUP BY is_done
"""