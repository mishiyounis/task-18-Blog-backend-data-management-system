import sqlite3
from datetime import datetime

DB_NAME = "blog.db"

# ==================== DATABASE SETUP ====================
def init_database():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        
        # Users Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                full_name TEXT,
                bio TEXT,
                role TEXT DEFAULT 'user',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Posts Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_id TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                author_id INTEGER,
                author_name TEXT,
                category TEXT,
                tags TEXT,
                likes INTEGER DEFAULT 0,
                dislikes INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (author_id) REFERENCES users(id)
            )
        ''')
        
        # Comments Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_id TEXT NOT NULL,
                commenter_name TEXT NOT NULL,
                commenter_email TEXT,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (post_id) REFERENCES posts(post_id)
            )
        ''')
        
        # Create admin user if not exists
        cursor.execute("SELECT COUNT(*) FROM users WHERE username = ?", ("admin",))
        if cursor.fetchone()[0] == 0:
            from auth import hash_password
            cursor.execute('''
                INSERT INTO users (username, email, password_hash, full_name, role)
                VALUES (?, ?, ?, ?, ?)
            ''', ("admin", "admin@blog.com", hash_password("admin123"), "Administrator", "admin"))

# ==================== USER OPERATIONS ====================
def register_user(username, email, password, full_name="", bio=""):
    from auth import hash_password
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''
            INSERT INTO users (username, email, password_hash, full_name, bio, role)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (username, email, hash_password(password), full_name, bio, "user"))
        return True

def get_user_by_username(username):
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        return dict(conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone() or {})

def get_user_by_id(user_id):
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        return dict(conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone() or {})

def get_all_users():
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute("SELECT id, username, email, full_name, role, created_at FROM users")]

def update_user_profile(user_id, full_name=None, bio=None, email=None):
    with sqlite3.connect(DB_NAME) as conn:
        if full_name:
            conn.execute("UPDATE users SET full_name = ? WHERE id = ?", (full_name, user_id))
        if bio:
            conn.execute("UPDATE users SET bio = ? WHERE id = ?", (bio, user_id))
        if email:
            conn.execute("UPDATE users SET email = ? WHERE id = ?", (email, user_id))
    return True

# ==================== POST OPERATIONS ====================
def create_post(post_id, title, content, author_id, author_name, category, tags):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''
            INSERT INTO posts (post_id, title, content, author_id, author_name, category, tags)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (post_id, title, content, author_id, author_name, category, tags))
        return True

def get_all_posts(limit=50, offset=0):
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(
            "SELECT * FROM posts ORDER BY created_at DESC LIMIT ? OFFSET ?", (limit, offset)
        )]

def get_post_by_id(post_id):
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        return dict(conn.execute("SELECT * FROM posts WHERE post_id = ?", (post_id,)).fetchone() or {})

def get_posts_by_author(author_id):
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(
            "SELECT * FROM posts WHERE author_id = ? ORDER BY created_at DESC", (author_id,)
        )]

def get_posts_by_category(category):
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(
            "SELECT * FROM posts WHERE category LIKE ? ORDER BY created_at DESC", (f"%{category}%",)
        )]

def search_posts(keyword):
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        keyword = f"%{keyword}%"
        return [dict(row) for row in conn.execute(
            "SELECT * FROM posts WHERE title LIKE ? OR content LIKE ? OR tags LIKE ? OR category LIKE ?",
            (keyword, keyword, keyword, keyword)
        )]

def update_post(post_id, title=None, content=None, category=None, tags=None):
    with sqlite3.connect(DB_NAME) as conn:
        if title:
            conn.execute("UPDATE posts SET title = ?, updated_at = CURRENT_TIMESTAMP WHERE post_id = ?", (title, post_id))
        if content:
            conn.execute("UPDATE posts SET content = ?, updated_at = CURRENT_TIMESTAMP WHERE post_id = ?", (content, post_id))
        if category:
            conn.execute("UPDATE posts SET category = ?, updated_at = CURRENT_TIMESTAMP WHERE post_id = ?", (category, post_id))
        if tags:
            conn.execute("UPDATE posts SET tags = ?, updated_at = CURRENT_TIMESTAMP WHERE post_id = ?", (tags, post_id))
    return True

def delete_post(post_id):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("DELETE FROM comments WHERE post_id = ?", (post_id,))
        conn.execute("DELETE FROM posts WHERE post_id = ?", (post_id,))
        return True

def update_post_likes(post_id, change):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("UPDATE posts SET likes = likes + ? WHERE post_id = ?", (change, post_id))
        return True

def update_post_dislikes(post_id, change):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("UPDATE posts SET dislikes = dislikes + ? WHERE post_id = ?", (change, post_id))
        return True

# ==================== COMMENT OPERATIONS ====================
def add_comment(post_id, commenter_name, commenter_email, content):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''
            INSERT INTO comments (post_id, commenter_name, commenter_email, content)
            VALUES (?, ?, ?, ?)
        ''', (post_id, commenter_name, commenter_email, content))
        return True

def get_comments_by_post(post_id):
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(
            "SELECT * FROM comments WHERE post_id = ? ORDER BY created_at DESC", (post_id,)
        )]

def delete_comment(comment_id):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
        return True

def get_all_comments(limit=100):
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(
            "SELECT * FROM comments ORDER BY created_at DESC LIMIT ?", (limit,)
        )]

# ==================== STATISTICS ====================
def get_blog_stats():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM posts")
        total_posts = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM users")
        total_users = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM comments")
        total_comments = cursor.fetchone()[0]
        
        cursor.execute("SELECT SUM(likes) FROM posts")
        total_likes = cursor.fetchone()[0] or 0
        
        return {
            'total_posts': total_posts,
            'total_users': total_users,
            'total_comments': total_comments,
            'total_likes': total_likes
        }