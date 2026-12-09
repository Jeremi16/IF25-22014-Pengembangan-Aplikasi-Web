from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(title="API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]

class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF25-\d{5}$")
    nama: str = Field(min_length=3, max_length=100)
    sks: int = Field(ge=1, le=6)


class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int


def cari(kode: str):
    for m in DATA:
        if m["kode"] == kode:
            return m
    return None

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(sks: int | None = None, batas: int = Query(default=10, ge=1)):
    hasil = DATA
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:batas]

@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str):
    m = cari(kode)
    if m is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    return m

@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}

@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(data: MatkulIn):
    if cari(data.kode) is not None:
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")
    baru = data.model_dump()
    DATA.append(baru)
    return baru

@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data: MatkulIn):
    m = cari(kode)
    if m is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    m.update(data.model_dump())
    return m

@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    m = cari(kode)
    if m is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    DATA.remove(m)
