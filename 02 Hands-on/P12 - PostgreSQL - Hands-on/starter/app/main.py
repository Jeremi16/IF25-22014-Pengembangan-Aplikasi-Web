from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF25-\d{5}$")
    nama: str = Field(min_length=3, max_length=100)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


class MatkulOut(MatkulIn):
    id: int


@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(db: Session = Depends(get_db)):
    return db.scalars(select(Matkul).order_by(Matkul.kode)).all()


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(data: MatkulIn, db: Session = Depends(get_db)):
    sudah_ada = db.scalar(select(Matkul).where(Matkul.kode == data.kode))
    if sudah_ada:
        raise HTTPException(status_code=409, detail="Kode sudah ada")

    mk = Matkul(**data.model_dump())
    db.add(mk)
    db.commit()
    db.refresh(mk)
    return mk