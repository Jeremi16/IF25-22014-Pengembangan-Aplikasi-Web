from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Kategori, Wisata

app = FastAPI(title="API Destinasi Wisata Lampung")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # alamat dev server Vite
    allow_methods=["*"],
    allow_headers=["*"],
)


# Nama field disamakan dengan yang dipakai website (hargaTiket, jamBuka)
class WisataIn(BaseModel):
    judul: str = Field(min_length=3, max_length=100)
    kategori: str = Field(min_length=1, max_length=30)
    kabupaten: str = Field(min_length=1, max_length=50)
    hargaTiket: int = Field(ge=0)
    jamBuka: str = Field(min_length=1, max_length=20)


class WisataOut(WisataIn):
    id: int


def ke_out(w: Wisata) -> WisataOut:
    return WisataOut(
        id=w.id,
        judul=w.judul,
        kategori=w.kategori.nama,
        kabupaten=w.kabupaten,
        hargaTiket=w.harga_tiket,
        jamBuka=w.jam_buka,
    )


def cari_kategori(db: Session, nama: str) -> Kategori:
    kategori = db.scalar(select(Kategori).where(Kategori.nama == nama))
    if not kategori:
        raise HTTPException(status_code=422, detail=f"Kategori '{nama}' tidak ada")
    return kategori


def cari_wisata(db: Session, id: int) -> Wisata:
    wisata = db.get(Wisata, id)
    if not wisata:
        raise HTTPException(status_code=404, detail="Wisata tidak ditemukan")
    return wisata


@app.get("/kategori", response_model=list[str])
def daftar_kategori(db: Session = Depends(get_db)):
    return db.scalars(select(Kategori.nama).order_by(Kategori.nama)).all()


@app.get("/wisata", response_model=list[WisataOut])
def daftar_wisata(db: Session = Depends(get_db)):
    return [ke_out(w) for w in db.scalars(select(Wisata).order_by(Wisata.id))]


@app.get("/wisata/{id}", response_model=WisataOut)
def detail_wisata(id: int, db: Session = Depends(get_db)):
    return ke_out(cari_wisata(db, id))


@app.post("/wisata", response_model=WisataOut, status_code=201)
def tambah_wisata(data: WisataIn, db: Session = Depends(get_db)):
    wisata = Wisata(
        judul=data.judul,
        kategori=cari_kategori(db, data.kategori),
        kabupaten=data.kabupaten,
        harga_tiket=data.hargaTiket,
        jam_buka=data.jamBuka,
    )
    db.add(wisata)
    db.commit()
    db.refresh(wisata)
    return ke_out(wisata)


@app.put("/wisata/{id}", response_model=WisataOut)
def ubah_wisata(id: int, data: WisataIn, db: Session = Depends(get_db)):
    wisata = cari_wisata(db, id)
    wisata.judul = data.judul
    wisata.kategori = cari_kategori(db, data.kategori)
    wisata.kabupaten = data.kabupaten
    wisata.harga_tiket = data.hargaTiket
    wisata.jam_buka = data.jamBuka
    db.commit()
    db.refresh(wisata)
    return ke_out(wisata)


@app.delete("/wisata/{id}", status_code=204)
def hapus_wisata(id: int, db: Session = Depends(get_db)):
    db.delete(cari_wisata(db, id))
    db.commit()
    return Response(status_code=204)
