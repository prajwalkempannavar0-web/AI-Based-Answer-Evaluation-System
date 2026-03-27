import re
import pdfplumber

def extract_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def extract_questions_and_marks(text):
    questions = []
    pattern = r"(Q\d+.*?)(\((\d+)\s*Marks?\))"

    for match in re.finditer(pattern, text):
        question_text = match.group(1).strip()
        marks = int(match.group(3))
        questions.append((question_text, marks))

    return questions
