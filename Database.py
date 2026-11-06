from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


engine = create_engine("sqlite:///test.db",echo=True)
session_maker = sessionmaker(engine)


class Base(DeclarativeBase): 
    pass


def create_tables():
    Base.metadata.create_all(bind=engine)