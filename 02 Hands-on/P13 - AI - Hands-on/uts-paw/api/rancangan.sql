-- Rancangan tabel Tugas 3: Destinasi Wisata Lampung
-- Relasi: satu kategori punya banyak wisata (1-N)

CREATE TABLE kategori (
  id SERIAL PRIMARY KEY,
  nama VARCHAR(30) NOT NULL UNIQUE
);

CREATE TABLE wisata (
  id SERIAL PRIMARY KEY,
  judul VARCHAR(100) NOT NULL,
  kategori_id INT NOT NULL REFERENCES kategori(id),
  kabupaten VARCHAR(50) NOT NULL,
  harga_tiket INT NOT NULL CHECK (harga_tiket >= 0),
  jam_buka VARCHAR(20) NOT NULL
);
