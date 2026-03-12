
import re

def clean_financial_text(text):

    text = re.sub(r'\s+', ' ', text)


    text = text.replace('$', '').replace(',', '')
    return text.strip()