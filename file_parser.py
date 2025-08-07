import pandas as pd
import PyPDF2

def parse_excel(file_path):
    df = pd.read_excel(file_path)
    return df

def parse_pdf(file_path):
    text = ''
    with open(file_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    return text
