from app.rag.ingestion.ipc_pdf_extractor import extract_text_from_pdf

text = extract_text_from_pdf("data/raw/the_code_of_criminal_procedure,_1973.pdf")

print(text[:20000])
