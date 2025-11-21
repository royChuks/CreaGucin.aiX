"""
Local storage management using SQLite
"""
import sqlite3
import os

class LocalStorage:
    def __init__(self, db_path="data/database/creagucin.db"):
        self.db_path = db_path
        self.ensure_database()
        
    def ensure_database(self):
        """Create database and tables if they don't exist"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create media table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS media (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                media_type TEXT NOT NULL,
                original_path TEXT,
                compressed_path TEXT,
                thumbnail_path TEXT,
                file_size INTEGER,
                compressed_size INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create insights table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS insights (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                media_id INTEGER,
                insight_type TEXT,
                data TEXT,
                confidence REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (media_id) REFERENCES media (id)
            )
        ''')
        
        conn.commit()
        conn.close()
        
    def save_media(self, media_data):
        """Save media metadata to database"""
        # TODO: Implement media saving
        pass
        
    def get_media_list(self):
        """Retrieve list of all media"""
        # TODO: Implement media retrieval
        pass
