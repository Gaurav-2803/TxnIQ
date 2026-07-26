from app.extensions import db
from datetime import datetime


class GoogleAccountModel:
    @staticmethod
    def save_account(
        email: str,
        access_token: str,
        refresh_token: str | None,
        token_uri: str | None,
        client_id: str | None,
        client_secret: str | None,
        scopes: str | None,
        expiry: datetime | None,
        user_id: str | None = None,
    ) -> int:
        """
        Inserts or updates a Google account in the database.
        """
        conn = db.get_connection()
        if not conn:
            raise Exception("Failed to get database connection")

        try:
            cursor = conn.cursor()
            query = """
                INSERT INTO google_accounts (
                    email, access_token, refresh_token, token_uri, client_id, client_secret, scopes, expiry, user_id
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    access_token = VALUES(access_token),
                    refresh_token = COALESCE(VALUES(refresh_token), refresh_token),
                    token_uri = VALUES(token_uri),
                    client_id = VALUES(client_id),
                    client_secret = VALUES(client_secret),
                    scopes = VALUES(scopes),
                    expiry = VALUES(expiry),
                    user_id = COALESCE(VALUES(user_id), user_id)
            """
            cursor.execute(
                query,
                (
                    email,
                    access_token,
                    refresh_token,
                    token_uri,
                    client_id,
                    client_secret,
                    scopes,
                    expiry,
                    user_id,
                ),
            )
            conn.commit()
            return cursor.lastrowid
        except Exception as e:
            conn.rollback()
            raise Exception(f"Database error in save_account: {e}")
        finally:
            if "cursor" in locals():
                cursor.close()
            conn.close()

    @staticmethod
    def fetch_account(email: str) -> dict | None:
        """
        Fetches the Google account credentials for a given email.
        """
        conn = db.get_connection()
        if not conn:
            raise Exception("Failed to get database connection")

        try:
            cursor = conn.cursor()
            query = "SELECT id, user_id, email, access_token, refresh_token, token_uri, client_id, client_secret, scopes, expiry FROM google_accounts WHERE email = %s"
            cursor.execute(query, (email,))
            result = cursor.fetchone()
            if result:
                return {
                    "id": result[0],
                    "user_id": result[1],
                    "email": result[2],
                    "access_token": result[3],
                    "refresh_token": result[4],
                    "token_uri": result[5],
                    "client_id": result[6],
                    "client_secret": result[7],
                    "scopes": result[8],
                    "expiry": result[9],
                }
            return None
        except Exception as e:
            raise Exception(f"Database error in fetch_account: {e}")
        finally:
            if "cursor" in locals():
                cursor.close()
            conn.close()

    @staticmethod
    def fetch_all() -> list[dict]:
        """
        Fetches all Google accounts.
        """
        conn = db.get_connection()
        if not conn:
            raise Exception("Failed to get database connection")

        try:
            cursor = conn.cursor()
            query = "SELECT id, user_id, email, access_token, refresh_token, token_uri, client_id, client_secret, scopes, expiry FROM google_accounts"
            cursor.execute(query)
            rows = cursor.fetchall()
            results = []
            for result in rows:
                results.append(
                    {
                        "id": result[0],
                        "user_id": result[1],
                        "email": result[2],
                        "access_token": result[3],
                        "refresh_token": result[4],
                        "token_uri": result[5],
                        "client_id": result[6],
                        "client_secret": result[7],
                        "scopes": result[8],
                        "expiry": result[9],
                    }
                )
            return results
        except Exception as e:
            raise Exception(f"Database error in fetch_all: {e}")
        finally:
            if "cursor" in locals():
                cursor.close()
            conn.close()
