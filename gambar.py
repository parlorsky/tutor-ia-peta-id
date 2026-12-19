"""Gambar peta pagi sesuai koordinat dan ruas dalam kampung.json."""
from pathlib import Path
from xml.etree import ElementTree as ET

from rute import DATA, KASUS, TITIK, meter

BIRU = "#153657"
HIJAU = "#08655d"
MERAH = "#a33326"
KERTAS = "#fffdf7"


def posisi(t):
    x, y = TITIK[t]
    return 116 + 80*x, 298 - 80*y


def gambar():
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width="952", height="750",
                     viewBox="0 0 952 750", role="img", **{
                         "aria-labelledby": "judul info", "xml:lang": "id",
                         "font-family": "Arial,Helvetica,sans-serif"})

    def tambah(tag, **atribut):
        return ET.SubElement(svg, tag, {k.replace("_", "-"): str(v) for k, v in atribut.items()})

    def teks(x, y, isi, besar=18, warna=BIRU, tebal=600, rata="middle"):
        tambah("text", x=x, y=y, fill=warna, font_size=besar, font_weight=tebal,
               text_anchor=rata).text = isi

    def garis(x1, y1, x2, y2, warna, lebar, **opsi):
        tambah("line", x1=x1, y1=y1, x2=x2, y2=y2, stroke=warna, stroke_width=lebar, **opsi)

    tambah("title", id="judul").text = "Kampung Dua Tepi · kondisi pagi"
    tambah("desc", id="info").text = (
        "Peta fiktif dari A ke D. Setiap kotak bersisi 1 cm pada peta asli. "
        + "Koordinat dalam cm: " + ", ".join(f"{t} ({x}, {y})" for t, (x, y) in TITIK.items())
        + ". Jalan dua arah: " + ", ".join(DATA["ruas"]) + ". BC ditutup.")
    tambah("rect", width=952, height=750, rx=28, fill=KERTAS)
    teks(36, 49, "Kampung Dua Tepi", 30, rata="start")
    teks(916, 47, "PAGI   /   A → D", 20, HIJAU, rata="end")
    tambah("rect", x=36, y=78, width=880, height=590, fill="#f3f4e7", rx=14)
    tambah("rect", x=435, y=78, width=82, height=590, fill="#b6dff4")
    for x in range(116, 916, 80):
        garis(x, 78, x, 668, "#c9d7cb", 1)
    for y in range(138, 668, 80):
        garis(36, y, 916, y, "#c9d7cb", 1)
    teks(476, 466, "Sungai", 17, "#235074")
    for ruas in DATA["ruas"]:
        a, b = ruas
        titik = (*posisi(a), *posisi(b))
        if ruas in KASUS["pagi"]["tutup"]:
            garis(*titik, MERAH, 6, stroke_dasharray="11 9", id=ruas)
        else:
            garis(*titik, KERTAS, 15)
            garis(*titik, BIRU, 7, id=ruas)
    tambah("circle", cx=476, cy=298, r=23, fill=KERTAS)
    garis(463, 285, 489, 311, MERAH, 6)
    garis(489, 285, 463, 311, MERAH, 6)
    tambah("rect", x=421, y=329, width=110, height=32, rx=8, fill=KERTAS)
    teks(476, 351, "DITUTUP", 16, MERAH)
    for huruf in TITIK:
        x, y = posisi(huruf)
        warna = HIJAU if huruf in "AD" else BIRU
        tambah("circle", id=huruf, cx=x, cy=y, r=23, stroke=warna, stroke_width=4, fill=KERTAS)
        teks(x, y+8, huruf, 24, warna)
    teks(116, 257, "Pasar", 19, HIJAU)
    teks(836, 257, "Sekolah", 19, HIJAU)
    garis(849, 155, 849, 206, BIRU, 3)
    tambah("path", d="M849 140 L839 165 L849 160 L859 165 Z", fill=BIRU)
    teks(849, 126, "U", 20)
    teks(36, 717, f"1 kotak = 1 cm pada peta asli = {meter(1):g} m", 19, rata="start")
    garis(653, 709, 813, 709, BIRU, 7)
    for i in range(3):
        garis(653+80*i, 699, 653+80*i, 719, BIRU, 3)
    teks(834, 716, f"{meter(2):g} m", 19, rata="start")
    ET.indent(svg)
    return ET.tostring(svg, encoding="unicode") + "\n"


if __name__ == "__main__":
    Path(__file__).with_name("pagi.svg").write_text(gambar(), encoding="utf-8")
