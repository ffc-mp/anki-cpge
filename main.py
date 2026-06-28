from pdf_tools.pdf_reader import PDFReader

PDF = "cours/Chap1 Filtrage analogique d'un signal périodique.pdf"

reader = PDFReader(PDF)

print("=" * 60)
print("LECTURE DU PDF")
print("=" * 60)

print(f"Nombre de pages : {reader.page_count}")

print("\nPremiers caractères de la page 1 :\n")

texte = reader.get_page_text(0)

print(texte[:2000])