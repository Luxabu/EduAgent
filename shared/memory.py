# shared/memory.py
import sqlite3
import json
from datetime import datetime
from .config import Config
import os

class Memory:
    def __init__(self):
        # Đảm bảo thư mục data tồn tại
        os.makedirs("data", exist_ok=True)
        
        self.conn = sqlite3.connect(Config.DB_PATH, check_same_thread=False)
        self._create_tables()
    
    def _create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                role TEXT,
                content TEXT,
                intent TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_profiles (
                user_id TEXT PRIMARY KEY,
                education_level TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()
    
    def add_message(self, session_id: str, role: str, content: str, intent: str = None):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO chat_history (session_id, role, content, intent) VALUES (?, ?, ?, ?)",
            (session_id, role, content, intent)
        )
        self.conn.commit()
    
    def get_history(self, session_id: str, limit: int = 10):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT role, content FROM chat_history WHERE session_id = ? ORDER BY timestamp DESC LIMIT ?",
            (session_id, limit)
        )
        rows = cursor.fetchall()
        return [{"role": row[0], "content": row[1]} for row in reversed(rows)]
    
    def set_user_profile(self, user_id: str, level: str):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT OR REPLACE INTO user_profiles (user_id, education_level) VALUES (?, ?)",
            (user_id, level)
        )
        self.conn.commit()
    
    def get_user_profile(self, user_id: str):
        cursor = self.conn.cursor()
        cursor.execute("SELECT education_level FROM user_profiles WHERE user_id = ?", (user_id,))
        row = cursor.fetchone()
        return row[0] if row else None
    
    def close(self):
        self.conn.close()