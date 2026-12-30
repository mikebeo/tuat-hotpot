import os
import streamlit as st
from database.connection import get_connection
from security.password import hash_password, verify_password

def get_secret(name, default=None):
    try:
        value = st.secrets.get(name, default)
        if value:
            return value
    except Exception:
        pass
    return os.getenv(name, default)

def ensure_admin():
    username = get_secret("ADMIN_USERNAME", "admin")
    password = get_secret("ADMIN_PASSWORD")
    if not password:
        return
    with get_connection() as conn:
        row = conn.execute("SELECT id FROM users WHERE username=?", (username,)).fetchone()
        if not row:
            conn.execute("INSERT INTO users(username,password_hash,full_name,role) VALUES (?,?,?,?)",
                         (username, hash_password(password), "System Administrator", "Admin"))
            conn.commit()

def login(username, password):
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM users WHERE username=? AND active=1", (username,)).fetchone()
    if row and verify_password(password, row["password_hash"]):
        return {"id": row["id"], "username": row["username"], "full_name": row["full_name"], "role": row["role"]}
    return None

def logout():
    st.session_state.user = None
