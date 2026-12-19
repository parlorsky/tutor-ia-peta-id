"""Pembanding independen dengan panjang ruas dan rute acuan dari hitungan tangan."""
import subprocess
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

import gambar
import rute

ROOT = Path(__file__).parent
METER = {"AB": 75, "BC": 75, "CD": 75, "BE": 50, "EF": 75, "FC": 50,
         "BG": 100, "GH": 75, "HC": 100, "AG": 125, "HD": 125}
ACUAN = {
    "pagi": ("A", "D", {"BC"}, 325, ["ABEFCD", "AGHD"]),
    "siang": ("B", "D", {"BC", "EF"}, 300, ["BGHD"]),
    "banjir": ("A", "D", {"BC", "EF", "GH"}, None, []),
}


def semua(jalur, tujuan, tutup, jarak=0):
    """Coba setiap lintasan tanpa mengulangi titik, termasuk jalan arah balik."""
    if jalur[-1] == tujuan:
        yield jarak, jalur
        return
    for ruas, panjang in METER.items():
        if ruas in tutup or jalur[-1] not in ruas:
            continue
        tujuan_baru = ruas.replace(jalur[-1], "")
        if tujuan_baru not in jalur:
            yield from semua(jalur+tujuan_baru, tujuan, tutup, jarak+panjang)


class UjiRute(unittest.TestCase):
    def test_satuan(self):
        self.assertEqual(rute.meter(1), 25)
        self.assertEqual(rute.meter(rute.panjang("A", "D")), 225)
        self.assertEqual(set(rute.DATA["ruas"]), set(METER))
        for ruas, meter in METER.items():
            self.assertEqual(rute.meter(rute.panjang(*ruas)), meter)

    def test_semua_lintasan(self):
        for kasus, (awal, akhir, tutup, target, daftar) in ACUAN.items():
            pilihan = sorted(semua(awal, akhir, tutup))
            self.assertEqual([p for d, p in pilihan if d == target], daftar)
            self.assertEqual(pilihan[0][0] if pilihan else None, target)
            cm, hasil = rute.terpendek(kasus)
            self.assertEqual(hasil, daftar)
            self.assertEqual(rute.meter(cm) if cm is not None else None, target)
            for d, p in pilihan:
                self.assertEqual(rute.meter(sum(rute.periksa(kasus, p))), d)

    def test_buka_tutup(self):
        for kasus, (_, _, tutup, _, _) in ACUAN.items():
            jaringan = rute.jaringan(kasus)
            for a, b in METER:
                self.assertEqual(b in jaringan[a], a+b not in tutup)
                self.assertEqual(a in jaringan[b], a+b not in tutup)

    def test_penolakan(self):
        for kasus, jalur, alasan in [("pagi", "ABCD", "ditutup"), ("pagi", "AD", "tidak ada"),
                                     ("pagi", "AXD", "Titik"), ("siang", "BEFCD", "ditutup"),
                                     ("siang", "AGHD", "harus"), ("banjir", "AGHD", "ditutup")]:
            with self.assertRaisesRegex(ValueError, alasan):
                rute.periksa(kasus, jalur)

    def test_peta(self):
        svg = (ROOT / "pagi.svg").read_text(encoding="utf-8")
        self.assertEqual(gambar.gambar(), svg)
        akar = ET.fromstring(svg)
        for ruas, m in METER.items():
            garis = akar.find(f".//*[@id='{ruas}']")
            self.assertEqual("stroke-dasharray" in garis.attrib, ruas == "BC")
            x, y, u, v = [int(garis.get(s)) for s in ("x1", "y1", "x2", "y2")]
            self.assertEqual((x-u)**2 + (y-v)**2, (m*80/25)**2)
            for nama, posisi in zip(ruas, [(x, y), (u, v)]):
                simpul = akar.find(f".//*[@id='{nama}']")
                self.assertEqual((int(simpul.get("cx")), int(simpul.get("cy"))), posisi)

    def test_salin_dari_panduan(self):
        teks = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("A–G–H–D", teks)
        for jalur in ("A–G–H–D", "A-G-H-D", "AGHD", "a–g–h–d"):
            with self.subTest(jalur=jalur):
                hasil = subprocess.run([sys.executable, "-B", str(ROOT/"rute.py"), "pagi", jalur],
                                       text=True, capture_output=True, check=True)
                self.assertIn("325 m", hasil.stdout)
                self.assertIn("Sudah terpendek", hasil.stdout)

    def test_pemisah_tidak_sah(self):
        for jalur in ("A G H D", "A–G–H–D–", "A–G––H–D", "A–G-H-D", "A—G—H—D",
                      "A/G/H/D", "A,G,H,D", "A-GH-D", "A−G−H−D", "AG.HD", ""):
            with self.subTest(jalur=jalur):
                hasil = subprocess.run([sys.executable, "-B", str(ROOT/"rute.py"), "pagi", jalur],
                                       text=True, capture_output=True)
                self.assertEqual(hasil.returncode, 2)
                self.assertIn("satu huruf", hasil.stderr)
                self.assertFalse(hasil.stdout)

    def test_terminal(self):
        for kasus, jalur, kode, kata in [
            ("pagi", "a-g-h-d", 0, "325 m"), ("pagi", "ABGHD", 0, "lebih pendek"),
            ("pagi", "ABCD", 2, "ditutup"), ("pagi", "A--G-H-D", 2, "satu huruf"),
            ("siang", "--kunci", 0, "300 m"), ("banjir", "--kunci", 0, "Tidak ada rute")
        ]:
            proses = subprocess.run([sys.executable, "-B", str(ROOT/"rute.py"), kasus, jalur],
                                    text=True, capture_output=True)
            self.assertEqual(proses.returncode, kode)
            self.assertIn(kata, proses.stdout + proses.stderr)


if __name__ == "__main__":
    unittest.main()
