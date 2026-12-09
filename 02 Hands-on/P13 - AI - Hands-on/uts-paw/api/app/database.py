import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

load_dotenv(Path(__file__).resolve().parent.parent / ".env")
# pool_pre_ping: cek koneksi dulu sebelum dipakai, supaya koneksi yang sudah putus tidak dipakai ulang
engine = create_engine(os.environ["DATABASE_URL"], pool_pre_ping=True)


class Base(DeclarativeBase):
    pass


def get_db():
    db = Session(engine)
    try:
        yield db
    finally:
        db.close()
