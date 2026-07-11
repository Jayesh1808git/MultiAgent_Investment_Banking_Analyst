import time
import fitz
import pdfplumber

pdf_path = "data/uploads/2025_AnnualReport.pdf"

print("Benchmarking PDF Ingestion methods...")

# 1. Existing method (fitz + pdfplumber)
start = time.time()
document = fitz.open(pdf_path)
plumber_pdf = pdfplumber.open(pdf_path)
count = 0
for page_number in range(len(document)):
    page = document[page_number]
    text = page.get_text("text")
    plumber_page = plumber_pdf.pages[page_number]
    extracted_tables = plumber_page.extract_tables()
    for table in extracted_tables:
        count += 1
document.close()
plumber_pdf.close()
print(f"Fitz + pdfplumber: {time.time() - start:.4f} seconds (found {count} tables)")

# 2. Fitz-only method
start = time.time()
document = fitz.open(pdf_path)
count = 0
for page_number in range(len(document)):
    page = document[page_number]
    text = page.get_text("text")
    tables = page.find_tables()
    for table in tables:
        extracted_table = table.extract()
        count += 1
document.close()
print(f"Fitz-only: {time.time() - start:.4f} seconds (found {count} tables)")
