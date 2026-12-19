"""Periksa satu rute atau cari semua rute terpendek di Kampung Dua Tepi."""
import argparse
import json
from heapq import heappop, heappush
from math import isqrt
from pathlib import Path

DATA = json.loads(Path(__file__).with_name("kampung.json").read_text(encoding="utf-8"))
TITIK = DATA["titik_cm"]
KASUS = DATA["kasus"]


def panjang(a, b):
    """Panjang pada peta asli, dalam cm. Semua ruas di sini bernilai bulat."""
    x, y = TITIK[a]
    u, v = TITIK[b]
    kuadrat = (x-u)**2 + (y-v)**2
    cm = isqrt(kuadrat)
    if cm == 0 or cm**2 != kuadrat:
        raise ValueError(f"Panjang ruas {a}{b} harus positif dan bulat.")
    return cm


def meter(cm):
    return cm * DATA["skala"] / 100


def jaringan(kasus):
    jalan = {a: {} for a in TITIK}
    aturan = KASUS[kasus]
    for ruas in DATA["ruas"]:
        if ruas in aturan["tutup"]:
            continue
        a, b = ruas
        jalan[a][b] = jalan[b][a] = panjang(a, b)
    return jalan


def periksa(kasus, rute):
    aturan = KASUS[kasus]
    jalan = jaringan(kasus)
    if not rute or rute[0] != aturan["awal"] or rute[-1] != aturan["tujuan"]:
        raise ValueError(f'Rute harus dari {aturan["awal"]} ke {aturan["tujuan"]}.')
    for titik in rute:
        if titik not in TITIK:
            raise ValueError(f"Titik {titik} tidak ada.")
    hasil = []
    for a, b in zip(rute, rute[1:]):
        if b not in jalan[a]:
            tutup = aturan["tutup"]
            alasan = "ditutup" if a+b in tutup or b+a in tutup else "tidak ada"
            raise ValueError(f"Ruas {a}–{b} {alasan}.")
        hasil.append(jalan[a][b])
    return hasil


def terpendek(kasus):
    """Jarak minimum dalam cm dan semua rute seri. Tidak ada biaya nol."""
    jalan = jaringan(kasus)
    asal, akhir = (KASUS[kasus][k] for k in ("awal", "tujuan"))
    jarak, antrean = {asal: 0}, [(0, asal)]
    while antrean:
        biaya, a = heappop(antrean)
        if biaya != jarak[a]:
            continue
        for b, cm in jalan[a].items():
            baru = biaya + cm
            if baru < jarak.get(b, float("inf")):
                jarak[b] = baru
                heappush(antrean, (baru, b))

    def telusuri(a):
        if a == asal:
            yield asal
        for b, cm in jalan[a].items():
            if jarak[b] + cm == jarak[a]:
                for jalur in telusuri(b):
                    yield jalur + a

    if akhir not in jarak:
        return None, []
    return jarak[akhir], sorted(telusuri(akhir))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kasus", choices=sorted(KASUS))
    opsi = parser.add_mutually_exclusive_group(required=True)
    opsi.add_argument("rute", nargs="?", help="contoh A-G-H-D, A–G–H–D atau AGHD")
    opsi.add_argument("--kunci", action="store_true", help="tampilkan solusi")
    args = parser.parse_args()
    if args.kunci:
        cm, daftar = terpendek(args.kasus)
        if cm is None:
            print("Tidak ada rute yang terbuka.")
            return
        print(f"Minimum {cm} cm pada peta = {meter(cm):g} m.")
        for jalur in daftar:
            print("-".join(jalur))
        return
    # Terima juga tanda pisah pendek (U+2013) yang disalin dari panduan.
    raw = args.rute
    pemisah = "-" if "-" in raw else "–"
    bagian = raw.split(pemisah) if pemisah in raw else list(raw)
    if not bagian or any(len(t) != 1 or not t.isascii() or not t.isalpha() for t in bagian):
        parser.error("Gunakan satu huruf untuk setiap titik. Contoh: AGHD, A-G-H-D atau A–G–H–D.")
    rute = "".join(bagian).upper()
    try:
        ruas = periksa(args.kasus, rute)
    except ValueError as exc:
        parser.error(str(exc))
    cm = sum(ruas)
    print(f'Rute sah. {" + ".join(map(str, ruas))} = {cm} cm pada peta = {meter(cm):g} m.')
    print("Sudah terpendek." if cm == terpendek(args.kasus)[0] else "Masih ada rute lebih pendek.")


if __name__ == "__main__":
    main()
