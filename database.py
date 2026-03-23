import sqlite3

DB_NAME = 'todo.db'

def get_db():
    """Establish a connection to the database."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Allows accessing columns by name
    return conn

def init_db():
    """Create the tasks table if it doesn't exist."""
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed BOOLEAN NOT NULL DEFAULT 0
            )
        ''')

def get_all_tasks():
    """Retrieve all tasks from the database."""
    with get_db() as conn:
        tasks = conn.execute('SELECT * FROM tasks ORDER BY id DESC').fetchall()
    return tasks

def add_task(title):
    """Insert a new task with the given title."""
    with get_db() as conn:
        conn.execute('INSERT INTO tasks (title) VALUES (?)', (title,))

def update_task_status(task_id, completed):
    """Update the completed status of a task."""
    with get_db() as conn:
        conn.execute('UPDATE tasks SET completed = ? WHERE id = ?', (completed, task_id))

def delete_task(task_id):
    """Delete a task by its id."""
    with get_db() as conn:
        conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))