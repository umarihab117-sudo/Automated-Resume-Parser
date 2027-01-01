
#resume_reader.py

import logging
logging.getLogger('pdfminer').setLevel(logging.ERROR)
from docx import Document
import pdfplumber as pp
def resume_read(fname):
    text=''
    if fname.lower().endswith('.pdf'):
        with pp.open(fname) as pdf:
            for i in range(len(pdf.pages)):
                text+=pdf.pages[i].extract_text()+'\n'
    elif fname.lower().endswith('.docx'):
        doc=Document(fname)
        for i in doc.paragraphs:
            text+=i.text+'\n'
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    text+=cell.text+'\n'
        for section in doc.sections:
            for p in section.header.paragraphs:
                text+=p.text+'\n'
    return text