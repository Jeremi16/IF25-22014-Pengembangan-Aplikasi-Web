CREATE DATABASE krs_124140195;

INSERT INTO mahasiswa (nim, nama) VALUES ('124140195', 'Jeremi');

INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
  ((SELECT id FROM mahasiswa WHERE nim = '124140195'), (SELECT id FROM matkul WHERE kode = 'IF25-22014'), 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140195'), (SELECT id FROM matkul WHERE kode = 'IF25-21012'), 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140195'), (SELECT id FROM matkul WHERE kode = 'IF25-21020'), 3);

SELECT m.nim, m.nama AS mahasiswa, mk.kode, mk.nama AS matkul, mk.sks
FROM krs k
JOIN mahasiswa m ON m.id = k.mahasiswa_id
JOIN matkul mk ON mk.id = k.matkul_id
WHERE k.semester = 3
ORDER BY m.nim, mk.kode;

SELECT m.nim, m.nama, SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa m ON m.id = k.mahasiswa_id
JOIN matkul mk ON mk.id = k.matkul_id
GROUP BY m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC;