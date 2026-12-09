"use client";
import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";

const API = "http://localhost:8000";

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [memuat, setMemuat] = useState(true);
  const [gagal, setGagal] = useState("");
  const [form, setForm] = useState({ kode: "", nama: "", sks: "" });
  const [errKolom, setErrKolom] = useState({});
  const [pesan, setPesan] = useState("");

  async function muat() {
    try {
      const res = await fetch(`${API}/matkul`);
      if (!res.ok) throw new Error(res.status);
      setMatkul(await res.json());
      setGagal("");
    } catch {
      setGagal("Gagal memuat data dari API");
    } finally {
      setMemuat(false);
    }
  }

  useEffect(() => { muat(); }, []);

  async function kirim(e) {
    e.preventDefault();
    setErrKolom({});
    setPesan("");
    const res = await fetch(`${API}/matkul`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ...form, sks: Number(form.sks) }),
    });
    const isi = await res.json();
    if (res.status === 422) {
      const err = {};
      for (const d of isi.detail) err[d.loc[d.loc.length - 1]] = d.msg;
      setErrKolom(err);
    } else if (!res.ok) {
      setPesan(isi.detail);
    } else {
      setPesan(`Berhasil menambah ${isi.kode}`);
      setForm({ kode: "", nama: "", sks: "" });
      muat();
    }
  }

  return (
    <main>
      <h1>Mata kuliah</h1>
      {memuat && <p>Memuat...</p>}
      {gagal && <p role="alert">{gagal}</p>}
      {matkul.map((m) => <KartuMatkul key={m.kode} {...m} />)}

      <h2>Tambah mata kuliah</h2>
      <form onSubmit={kirim}>
        {["kode", "nama", "sks"].map((k) => (
          <div key={k}>
            <label>{k}: <input name={k} value={form[k]}
              onChange={(e) => setForm({ ...form, [k]: e.target.value })} /></label>
            {errKolom[k] && <small role="alert"> {errKolom[k]}</small>}
          </div>
        ))}
        <button>Simpan</button>
      </form>
      {pesan && <p>{pesan}</p>}
    </main>
  );
}
