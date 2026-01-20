import sqlite3
from datetime import datetime
from typing import List, Optional

class Task:
    def __init__(self, id: int, title: str, description: str, completed: bool, due_date: Optional[str]):
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
        self.due_date = due_date

    def __repr__(self):
        status = "✓" if self.completed else "○"
        return f"{status} [{self.id}] {self.title} - Due: {self.due_date or 'No date'}"

class Database:
    def __init__(self, db_name: str = "tasks.db"):
        self.db_name = db_name
        self.init_db()

    def init_db(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                completed BOOLEAN DEFAULT 0,
                due_date TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()

    def add_task(self, title: str, description: str = "", due_date: Optional[str] = None) -> int:
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO tasks (title, description, due_date)
            VALUES (?, ?, ?)
        ''', (title, description, due_date))
        conn.commit()
        task_id = cursor.lastrowid
        conn.close()
        return task_id

    def get_all_tasks(self) -> List[Task]:
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT id, title, description, completed, due_date FROM tasks')
        tasks = [Task(row[0], row[1], row[2], bool(row[3]), row[4]) for row in cursor.fetchall()]
        conn.close()
        return tasks

    def get_task(self, task_id: int) -> Optional[Task]:
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT id, title, description, completed, due_date FROM tasks WHERE id = ?', (task_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Task(row[0], row[1], row[2], bool(row[3]), row[4])
        return None

    def update_task(self, task_id: int, title: str = None, description: str = None, due_date: str = None):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        if title:
            cursor.execute('UPDATE tasks SET title = ? WHERE id = ?', (title, task_id))
        if description is not None:
            cursor.execute('UPDATE tasks SET description = ? WHERE id = ?', (description, task_id))
        if due_date:
            cursor.execute('UPDATE tasks SET due_date = ? WHERE id = ?', (due_date, task_id))
        conn.commit()
        conn.close()

    def mark_complete(self, task_id: int):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('UPDATE tasks SET completed = 1 WHERE id = ?', (task_id,))
        conn.commit()
        conn.close()

    def delete_task(self, task_id: int):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        conn.commit()
        conn.close()
