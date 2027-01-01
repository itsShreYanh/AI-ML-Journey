from PyPDF2 import PdfReader

import fitz

def read_pdf(pdf_path):
    doc = fitz.open(pdf_path)

    text = ""

    for page in doc:
        text += page.get_text("text") + "\n"

    return text.strip()
class KnowledgeBase:
    def __init__(self,pdfpath):
        self.path = pdfpath
        self.text = ""
        self.load_doc()
        
    def load_doc(self):
        self.text = read_pdf(self.path)
    def search(self, query):
        results = []

        sentences = self.text.split(".")

        for sentence in sentences:
            if query.lower() in sentence.lower():
                results.append(sentence.strip())

        return results
    def get_content(self,query):
        releventInfo = self.search(query)
        return "\n".join(releventInfo)
kb = KnowledgeBase(r"myAi\data\AboutShreyanshfor myAi.pdf")

print("PDF Loaded Successfully!")

print("\nSearch Results:")
print(kb.search("projects"))

print("\nContext:")
print(kb.get_content("projects"))