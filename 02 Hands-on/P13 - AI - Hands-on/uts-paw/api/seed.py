"""Isi data awal dari koleksi.json website UTS. Aman dijalankan berkali-kali."""
import json
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Kategori, Wisata

BERKAS = Path(__file__).resolve().parent.parent / "app" / "public" / "data" / "koleksi.json"

with Session(engine) as db:
    if db.scalar(select(Wisata).limit(1)):
        print("Data sudah ada, seed dilewati")
    else:
        data = json.loads(BERKAS.read_text(encoding="utf-8"))
        kategori = {}
        for nama in sorted({d["kategori"] for d in data}):
            kategori[nama] = Kategori(nama=nama)
            db.add(kategori[nama])
        for d in data:
            db.add(Wisata(
                judul=d["judul"],
                kategori=kategori[d["kategori"]],
                kabupaten=d["kabupaten"],
                harga_tiket=d["hargaTiket"],
                jam_buka=d["jamBuka"],
            ))
        db.commit()
        print(f"Seed selesai: {len(kategori)} kategori, {len(data)} wisata")
