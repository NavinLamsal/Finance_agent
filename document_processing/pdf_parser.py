import pdfplumber
import pandas as pd

def extract_financial_data(pdf_file):
    all_text=""
    all_tables=[]

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text= page.extract_text()
            if text:
                all_text += text + "\n"

            tables= page.extract_tables()
            for table in tables:
                if len(table) > 1:
                    df = pd.DataFrame(table[1:], columns=table[0])
                    all_tables.append(df)

    return all_text, all_tables