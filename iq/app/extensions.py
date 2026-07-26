import time
import logging
import mysql.connector
import mysql.connector.pooling
from app.config import Config

logger = logging.getLogger(__name__)


class DatabasePool:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabasePool, cls).__new__(cls)
            cls._instance.pool = None
        return cls._instance

    def init_pool(self):
        if self.pool is not None:
            return

        db_config = {
            "host": Config.DB_HOST,
            "user": Config.DB_USER,
            "password": Config.DB_PASSWORD,
            "port": Config.DB_PORT,
            "database": Config.DB_DATABASE,
            "autocommit": True,
        }

        retries = 3

        for attempt in range(retries):
            try:
                self._ensure_database_exists()

                self.pool = mysql.connector.pooling.MySQLConnectionPool(
                    pool_name=Config.POOL_NAME,
                    pool_size=Config.POOL_SIZE,
                    pool_reset_session=True,
                    **db_config,
                )

                conn = self.pool.get_connection()
                conn.ping(reconnect=True)
                conn.close()

                logger.info("MySQL pool created successfully")
                return

            except Exception as e:
                logger.warning(
                    "MySQL connection attempt %s/%s failed: %s",
                    attempt + 1,
                    retries,
                    e,
                )
                time.sleep(2)

        logger.error("MySQL pool creation failed permanently")
        self.pool = None

    def _ensure_database_exists(self):
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            port=Config.DB_PORT,
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.DB_DATABASE}")
        cursor.close()
        conn.close()

    def get_connection(self):
        if self.pool is None:
            self.init_pool()
        if self.pool is None:
            raise Exception("Database connection pool is not initialized")
        return self.pool.get_connection()


db = DatabasePool()
