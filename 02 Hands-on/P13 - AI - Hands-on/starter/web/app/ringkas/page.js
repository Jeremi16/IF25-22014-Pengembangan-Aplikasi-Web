"use client";
import { useRef, useState } from "react";

const API = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [hasil, setHasil] = useState(null);
  const [memuat, setMemuat] = useState(false);
  const [galat, setGalat] = useState("");
  const pengendali = useRef(null);

  async function ringkas() {
    setMemuat(true);
    setGalat("");
    setHasil(null);
    pengendali.current = new AbortController();
    try {
      const r = await fetch(`${API}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: pengendali.current.signal,
      });
      if (r.status === 422) throw new Error("Teks harus 50 sampai 4500 karakter.");
      if (r.status === 502) throw new Error("Layanan AI sedang bermasalah. Coba lagi nanti.");
      if (!r.ok) throw new Error(`Gagal meringkas (kode ${r.status}).`);
      const data = await r.json();
      setHasil({ ...data, poinTeks: data.poin.join("\n") });
    } catch (e) {
      if (e.name === "AbortError") setGalat("Permintaan dibatalkan.");
      else if (e instanceof TypeError) setGalat("Tidak bisa menghubungi server. Pastikan API berjalan.");
      else setGalat(e.message);
    } finally {
      setMemuat(false);
    }
  }

  function batal() {
    pengendali.current?.abort();
  }

  return (
    <main style={{ maxWidth: 640, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <h1>Ringkas pengumuman</h1>
      <textarea
        rows={8}
        style={{ width: "100%" }}
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        placeholder="Tempel teks pengumuman (minimal 50 karakter)"
      />
      <p style={{ fontSize: 12, color: "#666" }}>{teks.length} / 4500 karakter</p>
      <button onClick={ringkas} disabled={memuat || teks.length < 50}>
        {memuat ? "Meringkas..." : "Ringkas"}
      </button>{" "}
      {memuat && <button onClick={batal}>Batalkan</button>}

      {memuat && <p role="status">Sedang meringkas, biasanya 5 sampai 15 detik...</p>}
      {galat && <p role="alert" style={{ color: "crimson" }}>{galat}</p>}

      {hasil && (
        <section style={{ marginTop: "1rem", border: "1px solid #ccc", padding: "1rem" }}>
          <span style={{ background: "#ffe08a", padding: "2px 8px", borderRadius: 4, fontSize: 12 }}>
            Dibuat AI, periksa sebelum dipakai
          </span>
          <label style={{ display: "block", marginTop: 8 }}>
            Judul
            <input
              style={{ width: "100%" }}
              value={hasil.judul}
              onChange={(e) => setHasil({ ...hasil, judul: e.target.value })}
            />
          </label>
          <label style={{ display: "block", marginTop: 8 }}>
            Poin (satu per baris)
            <textarea
              rows={4}
              style={{ width: "100%" }}
              value={hasil.poinTeks}
              onChange={(e) => setHasil({ ...hasil, poinTeks: e.target.value })}
            />
          </label>
          <p>Kategori: {hasil.kategori}</p>
        </section>
      )}
    </main>
  );
}
