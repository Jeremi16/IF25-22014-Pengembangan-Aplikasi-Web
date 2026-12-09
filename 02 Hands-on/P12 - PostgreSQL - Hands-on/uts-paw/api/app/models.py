from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(30), unique=True)

    daftar_wisata: Mapped[list["Wisata"]] = relationship(back_populates="kategori")


class Wisata(Base):
    __tablename__ = "wisata"
    __table_args__ = (CheckConstraint("harga_tiket >= 0", name="harga_tiket_positif"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(100))
    kategori_id: Mapped[int] = mapped_column(ForeignKey("kategori.id"))
    kabupaten: Mapped[str] = mapped_column(String(50))
    harga_tiket: Mapped[int]
    jam_buka: Mapped[str] = mapped_column(String(20))

    kategori: Mapped[Kategori] = relationship(back_populates="daftar_wisata")
