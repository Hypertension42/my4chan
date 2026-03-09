import os
import aiosqlite

DB_NAME = "4chan.db"

async def init_db():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS posts(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                content TEXT,
                image_path TEXT,
                thumb_path TEXT
            )
            
        """)
        await db.commit()
        
async def add_post(title, content, image_path, thumb_path):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            "INSERT INTO posts (title, content, image_path, thumb_path) VALUES (?,?,?,?)",
            (title, content, image_path, thumb_path)
        )
        await db.commit()
        
async def get_posts():
    async with aiosqlite.connect(DB_NAME) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute("SELECT * FROM posts ORDER BY id DESC") as cursor: 
            rows = await cursor.fetchall()
            
            return [dict(row) for row in rows]