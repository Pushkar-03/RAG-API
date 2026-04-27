from app.rag.ingestion.ipc_pdf_extractor import extract_text_from_pdf
from app.rag.ingestion.ipc_parser import extract_ipc_sections

raw_text = extract_text_from_pdf("data/raw/ipc_act.pdf")
sections = extract_ipc_sections(raw_text)

print("Total sections extracted:", len(sections))
print("\nSample section:\n")
print(sections[1000])