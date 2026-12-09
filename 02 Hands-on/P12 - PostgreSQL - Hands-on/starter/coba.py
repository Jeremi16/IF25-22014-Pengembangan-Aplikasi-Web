from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    perintah = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    for mk in db.scalars(perintah):
        print(mk.kode, mk.nama, mk.sks)