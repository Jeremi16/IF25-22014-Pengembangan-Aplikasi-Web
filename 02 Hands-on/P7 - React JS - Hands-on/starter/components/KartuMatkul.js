import gaya from "./kartu.module.css";

export default function KartuMatkul({ kode, nama, sks }) {
  return (
    <article className={gaya.kartu}>
      <h3>{nama}</h3>
      <p>{kode} · {sks} SKS</p>
    </article>
  );
}
