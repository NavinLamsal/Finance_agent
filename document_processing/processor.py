from concurrent.futures import ThreadPoolExecutor
from .pdf_parser import extract_financial_data
from .text_normalizer import clean_financial_text

def process_file_item(file):
    """
    Processes a single file: extracts text and cleans it.
    """
    raw_text, tables = extract_financial_data(file)
    clean_text = clean_financial_text(raw_text)
    return {
        "name": file.name,
        "clean_text": clean_text,
        "tables": tables
    }

def process_files_parallel(uploaded_files, max_workers=4):
    """
    Processes multiple files in parallel using ThreadPoolExecutor.
    """
    results = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(process_file_item, uploaded_files))
    return results
