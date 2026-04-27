from app.rag.ingestion.ipc_pdf_extractor import extract_text_from_pdf
from app.rag.ingestion.crpc_parser import extract_crpc_sections

raw_text = extract_text_from_pdf("data/raw/the_code_of_criminal_procedure,_1973.pdf")
sections = extract_crpc_sections(raw_text)

print("Total CRPC sections:", len(sections))
print("\nSample:\n", sections[10])