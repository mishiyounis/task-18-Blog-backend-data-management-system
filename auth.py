import hashlib
import secrets

def hash_password(password):
    salt = secrets.token_hex(16)
    password_hash = hashlib.sha256((salt + password).encode()).hexdigest()
    return f"{salt}:{password_hash}"

def check_password(password, stored_hash):
    salt, original_hash = stored_hash.split(':')
    computed_hash = hashlib.sha256((salt + password).encode()).hexdigest()
    return secrets.compare_digest(computed_hash, original_hash)

def authenticate_user(username, password):
    import sqlite3
    from database import DB_NAME
    
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        
        if not user:
            return None
        
        if check_password(password, user['password_hash']):
            return dict(user)
        return None