from app.extensions import db
import hashlib
import os

def hash_password(password: str) -> str:
    salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt.hex() + ":" + key.hex()

def verify_password(stored_hash: str, password: str) -> bool:
    try:
        salt_hex, key_hex = stored_hash.split(":")
        salt = bytes.fromhex(salt_hex)
        key = bytes.fromhex(key_hex)
        new_key = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
        return new_key == key
    except Exception:
        return False

class UserModel:
    @staticmethod
    def create_user(email: str, password: str) -> int:
        conn = db.get_connection()
        if not conn:
            raise Exception("Failed to get database connection")
        
        password_hash = hash_password(password)
        try:
            cursor = conn.cursor()
            query = "INSERT INTO users (email, password_hash) VALUES (%s, %s)"
            cursor.execute(query, (email, password_hash))
            conn.commit()
            return cursor.lastrowid
        except Exception as e:
            conn.rollback()
            raise Exception(f"Database error in create_user: {e}")
        finally:
            if "cursor" in locals():
                cursor.close()
            conn.close()

    @staticmethod
    def get_user_by_email(email: str) -> dict | None:
        conn = db.get_connection()
        if not conn:
            raise Exception("Failed to get database connection")
        
        try:
            cursor = conn.cursor()
            query = "SELECT id, email, password_hash FROM users WHERE email = %s"
            cursor.execute(query, (email,))
            result = cursor.fetchone()
            if result:
                return {
                    "id": result[0],
                    "email": result[1],
                    "password_hash": result[2]
                }
            return None
        except Exception as e:
            raise Exception(f"Database error in get_user_by_email: {e}")
        finally:
            if "cursor" in locals():
                cursor.close()
            conn.close()
