import os
from pypdf import PdfWriter
from pypdf.annotations import Link
from pypdf.generic import NameObject, TextStringObject

CANDIDATES = [
    os.path.join("scripts", "PENUNTUN PRAKTIKUM FIX.pdf"),
    "PENUNTUN PRAKTIKUM FIX.pdf",
]
PDF_INPUT = next((p for p in CANDIDATES if os.path.exists(p)), None)
if not PDF_INPUT:
    raise FileNotFoundError("File 'PENUNTUN PRAKTIKUM FIX.pdf' belum ada di folder scripts/ maupun root proyek.")

PDF_OUTPUT = os.path.join("output", "PENUNTUN_PRAKTIKUM_FINAL.pdf")
FORM_URL = "https://praktikum-asam-basa.vercel.app/"

os.makedirs("output", exist_ok=True)

writer = PdfWriter(clone_from=PDF_INPUT)
last_page = writer.pages[-1]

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

if not updated:
    w = float(last_page.mediabox.width)
    h = float(last_page.mediabox.height)
    link = Link(
        rect=(w * 0.20, h * 0.19, w * 0.80, h * 0.29),
        url=FORM_URL,
    )
    writer.add_annotation(page_number=len(writer.pages) - 1, annotation=link)
    print("Link baru ditambahkan pada tombol SUBMIT JAWABAN.")

with open(PDF_OUTPUT, "wb") as f:
    writer.write(f)

print(f"Selesai! File PDF final tersimpan di: {PDF_OUTPUT}")
