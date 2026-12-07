from pypdf import PdfWriter
from pypdf.annotations import Link
from pypdf.generic import NameObject, TextStringObject

PDF_INPUT = "PENUNTUN PRAKTIKUM FIX.pdf"
PDF_OUTPUT = "PENUNTUN_PRAKTIKUM_FINAL.pdf"
FORM_URL = "https://praktikum-asam-basa.vercel.app"  # ganti dengan URL hosting index.html

writer = PdfWriter(clone_from=PDF_INPUT)
last_page = writer.pages[43]  # halaman 44 (indeks 43)

updated = False
if "/Annots" in last_page:
    for annot_ref in last_page["/Annots"]:
        annot = annot_ref.get_object()
        if annot.get("/Subtype") == "/Link" and "/A" in annot:
            action = annot["/A"].get_object()
            if "/URI" in action:
                print("Link lama ditemukan:", action["/URI"])
                action[NameObject("/URI")] = TextStringObject(FORM_URL)
                updated = True

# Jika belum ada objek Link sama sekali di halaman 44, tambahkan di area tombol SUBMIT JAWABAN
if not updated:
    w = float(last_page.mediabox.width)
    h = float(last_page.mediabox.height)
    link = Link(
        rect=(w * 0.25, h * 0.20, w * 0.75, h * 0.28),
        url=FORM_URL,
    )
    writer.add_annotation(page_number=43, annotation=link)
    print("Link baru ditambahkan ke halaman 44.")

with open(PDF_OUTPUT, "wb") as f:
    writer.write(f)

print(f"Selesai! File siap dibagikan: {PDF_OUTPUT}")