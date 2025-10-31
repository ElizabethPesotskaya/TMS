from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from HW16 import models

import config
from HW16.data_provider import DataProvider

DB_URI = f'postgresql+psycopg://{config.DB_USER}:{config.DB_PASSWORD}@{config.DB_HOST}:{config.DB_PORT}/{config.DB_NAME}'

engine = create_engine(DB_URI)


class ORMProvider(DataProvider):
    session = None

    @staticmethod
    def connect():
        if ORMProvider.session:
            print("Use existing ORM provider connection")
            return ORMProvider.session
        else:
            print("Create new ORM provider connection")
            ORMProvider.session = Session(engine)
            return ORMProvider.session

    @staticmethod
    def create_tables():
        models.Base.metadata.create_all(engine)

    @staticmethod
    def add_autor(name):
        with ORMProvider.connect() as session:
            author = models.Author(author_name=name)
            session.add(author)
            session.commit()
            return author.author_id

    @staticmethod
    def add_book(*args):
        title, publication_year, author_id = args
        with ORMProvider.connect() as session:
            book = models.Book(title=title, publication_year=publication_year, author_id=author_id)
            session.add(book)
            return book.book_id

    @staticmethod
    def add_genre(genre_name):
        with ORMProvider.connect() as session:
            genre = models.Genre(genre_name=genre_name)
            session.add(genre)
            return genre.genre_id

    @staticmethod
    def add_book_genre(book_id, genre_id):
        with ORMProvider.connect() as session:
            book_genre = models.BookGenre(book_id=book_id, genre_id=genre_id)
            session.add(book_genre)
            return book_genre.book_id, book_genre.genre_id

    @staticmethod
    def get_books_by_genre(genre_name):
        with ORMProvider.connect() as session:
            books = session.query(models.Book
                                  ).join(models.BookGenre
                                         ).join(models.Genre
                                                ).filter(models.Genre.genre_name.ilike(f"%{genre_name}%")).all()
            return [book.title for book in books]

    @staticmethod
    def get_books_by_autor_and_year(author_name, year):
        with ORMProvider.connect() as session:
            books = session.query(models.Book
                                  ).join(models.Author
                                         ).filter(models.Book.publication_year == int(year)
                                                  ).filter(models.Author.author_name.ilike(f"%{author_name}%")).all()
            return [(book.title, book.author_name, book.publication_year) for book in books]
