"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one short story in Indonesian (under 1000 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set. Pure standard library, no network access.
"""

import os
import sys

STORY = (
    "Setiap malam, Pak Darma menyalakan lampu meja di studio kecilnya dan "
    "menggambar pada seluloid bening: gadis kecil berpayung merah yang menari "
    "di antara tetes hujan. Sudah tiga puluh tahun ia menggambar untuk studio "
    "animasi, sampai mesin menggantikannya. Suatu malam, gadis itu bergerak "
    "sendiri — payung merahnya berputar pelan. Ia mengetuk kaca dari dalam gambar dan berbisik, \"Gambarkan aku "
    "pintu pulang.\" Pak Darma tertawa, lalu menangis. Tangannya yang gemetar "
    "mengambil kuas. Ia menggambar pintu kayu di tepi hujan, lengkap dengan "
    "gagang kuningan dan nomor rumah tujuh. Gadis itu melangkah keluar dari "
    "seluloid, memeluk bahunya sebentar, lalu menghilang ke dalam gambar "
    "pintu. Pagi harinya, seluloid itu kosong. Pak Darma tersenyum. Ia "
    "mengambil seluloid baru."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(STORY)
    except OSError:
        try:
            with open("entry.txt", "w", encoding="utf-8") as f:
                f.write(STORY)
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
