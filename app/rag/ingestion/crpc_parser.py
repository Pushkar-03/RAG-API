import re

def extract_crpc_sections(raw_text):
    text = raw_text.replace("\r", "")

    # Remove page numbers
    text = re.sub(r"\n\d+\n", "\n", text)

    # CRPC section pattern
    pattern = r"\n(\d+[A-Z]?)\.\s(.*?)—(.*?)(?=\n\d+[A-Z]?\.\s|\Z)"

    matches = re.findall(pattern, text, re.DOTALL)

    sections = []

    for match in matches:
        section_number = match[0].strip()
        section_title = match[1].strip()
        section_body = match[2].strip()

        sections.append({
            "act": "CRPC",
            "act_year": 1973,
            "section_number": section_number,
            "section_title": section_title,
            "content": section_body,
            "category": "procedure",
            "legal_domain": "criminal_procedure",
            "is_repealed": False,
            "source_type": "bare_act"
        })

    return sections