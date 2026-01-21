from docx import Document
import pandas as pd
import re

def word_to_excel(file_path):
    doc = Document(file_path)
    questions = []
    current_q = None
    
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text: continue
        
        # Sualı tapmaq (Rəqəmlə başlayan sətirlər)
        if re.match(r'^\d+[\.\)]', text):
            if current_q: questions.append(current_q)
            current_q = {'Sual': text, 'A': '', 'B': '', 'C': '', 'D': '', 'E': ''}
            
        # Variantları tapmaq (Artıq E variantı da var)
        elif text.startswith('A)'): current_q['A'] = text[2:].strip()
        elif text.startswith('B)'): current_q['B'] = text[2:].strip()
        elif text.startswith('C)'): current_q['C'] = text[2:].strip()
        elif text.startswith('D)'): current_q['D'] = text[2:].strip()
        elif text.startswith('E)'): current_q['E'] = text[2:].strip()

    if current_q: questions.append(current_q)
    pd.DataFrame(questions).to_excel("suallar.xlsx", index=False)
    print("Suallar (A-E variantları ilə) 'suallar.xlsx' faylına köçürüldü!")

word_to_excel("testArxitektura.docx")