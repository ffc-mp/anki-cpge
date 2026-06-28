import fitz


class PDFReader:
    def __init__(self, filename):
        self.filename = filename
        self.doc = fitz.open(filename)

    @property
    def page_count(self):
        return len(self.doc)

    def get_page_text(self, page_number):
        """Retourne le texte d'une page."""
        page = self.doc[page_number]
        return page.get_text()

    def get_all_text(self):
        """Retourne tout le texte du PDF."""
        texte = ""

        for page in self.doc:
            texte += page.get_text()
            texte += "\n"

        return texte