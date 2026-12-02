import os

import mysql.connector


class ConnectionHelper:
    """Satu-satunya pintu koneksi ke MySQL. Kredensial dapat diganti lewat
    environment variable (db_kos, db_kos_USER, db_kos_PASSWORD, ...)."""

    HOST = os.getenv("db_kos", "localhost")
    PORT = int(os.getenv("db_kos_PORT", "3306"))
    USER = os.getenv("db_kos_USER", "root")
    PASSWORD = os.getenv("db_kos_PASSWORD", "")
    DATABASE = os.getenv("db_kos_NAME", "db_kos")

    @classmethod
    def get_connection(cls):
        return mysql.connector.connect(
            host=cls.HOST, port=cls.PORT, user=cls.USER,
            password=cls.PASSWORD, database=cls.DATABASE,
        )
