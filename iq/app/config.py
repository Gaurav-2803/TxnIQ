import os
from dotenv import load_dotenv

# Try to load .env from the current working directory
env_path = os.path.join(os.getcwd(), ".env")
if os.path.exists(env_path):
    load_dotenv(env_path)
else:
    load_dotenv()  # Fallback to default behavior


class Config:
    """generate-service specific configuration."""

    # MySQL Config
    DB_HOST = os.environ.get("DB_HOST", "localhost")
    DB_PORT = int(os.environ.get("DB_PORT", 3306))
    DB_USER = os.environ.get("DB_USER", "root")
    DB_PASSWORD = os.environ.get("DB_PASSWORD", "root")
    DB_DATABASE = os.environ.get("DB_DATABASE", "txn_iq")
    POOL_NAME = os.environ.get("POOL_NAME", "txniq_pool")
    POOL_SIZE = int(os.environ.get("POOL_SIZE", 5))

    """ Gmail Scope """
    SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


SCOPES = Config.SCOPES
