import psycopg
import config
from HW16.data_provider import DataProvider
from HW16.raw_sql_queries import (CREATE_TABLE_QUERIES, INSERT_AUTHOR, INSERT_BOOK, INSERT_GENRE,
                                  INSERT_BOOK_GENRE, SELECT_BOOK_BY_GENRE, SELECT_BOOK_BY_AUTHOR_AND_YEAR)


class RawSQLProvider(DataProvider):
    connection = None

    @staticmethod
    def connect():
        if not RawSQLProvider.connection or RawSQLProvider.connection.closed:
            print("Create connection")
            RawSQLProvider.connection = psycopg.connect(
                f"dbname={config.DB_NAME} user={config.DB_USER} password={config.DB_PASSWORD} host={config.DB_HOST}")
            return RawSQLProvider.connection

        print("Use existing connection")
        return RawSQLProvider.connection

    @staticmethod
    def create_tables():
        with RawSQLProvider.connect() as conn:
            with conn.cursor() as cur:
                for q in CREATE_TABLE_QUERIES:
                    cur.execute(q)

    @staticmethod
    def add_autor(name):
        with RawSQLProvider.connect() as conn:
            with conn.cursor() as cur:
                cur.execute(INSERT_AUTHOR, (name,))
                return cur.fetchone()[0]

    @staticmethod
    def add_book(*args):
        title, publication_year, author_id = args
        with RawSQLProvider.connect() as conn:
            with conn.cursor() as cur:
                cur.execute(INSERT_BOOK, (title, publication_year, author_id))
                return cur.fetchone()[0]

    @staticmethod
    def add_genre(genre_name):
        with RawSQLProvider.connect() as conn:
            with conn.cursor() as cur:
                cur.execute(INSERT_GENRE, (genre_name,))
                return cur.fetchone()[0]

    @staticmethod
    def add_book_genre(book_id, genre_id):
        with RawSQLProvider.connect() as conn:
            with conn.cursor() as cur:
                cur.execute(INSERT_BOOK_GENRE, (book_id, genre_id))
                return cur.fetchone()

    @staticmethod
    def get_books_by_genre(genre_name):
        with RawSQLProvider.connect() as conn:
            with conn.cursor() as cur:
                cur.execute(SELECT_BOOK_BY_GENRE, (f"%{genre_name}%",))
                return cur.fetchall()

    @staticmethod
    def get_books_by_autor_and_year(author_name, year):
        with RawSQLProvider.connect() as conn:
            with conn.cursor() as cur:
                cur.execute(SELECT_BOOK_BY_AUTHOR_AND_YEAR, (f"%{author_name}%", year))
                return cur.fetchall()
