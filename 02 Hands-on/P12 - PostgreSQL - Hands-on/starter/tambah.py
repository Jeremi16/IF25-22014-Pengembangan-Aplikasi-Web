from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    db.add(Matkul(kode="IF25-21030", nama="Kecerdasan Buatan", sks=3))
    print("Berhasil ditambah")

    for mk in db.scalars(select(Matkul).order_by(Matkul.id)):
        print(mk.id, mk.kode, mk.nama)