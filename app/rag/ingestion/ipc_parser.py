import re

def extract_ipc_sections(raw_text):
    # Remove extra whitespace normalization
    text = raw_text.replace("\r", "")

    # Regex to match real IPC sections
    pattern = r"\n(\d+[A-Z]?)\.\s(.*?)—(.*?)(?=\n\d+[A-Z]?\.\s|\Z)"

    matches = re.findall(pattern, text, re.DOTALL)

    sections = []

    for match in matches:
        section_number = match[0].strip()
        section_title = match[1].strip()
        section_body = match[2].strip()

        sections.append({
            "act": "IPC",
            "section_number": section_number,
            "section_title": section_title,
            "content": section_body,
            "source_type": "bare_act"
        })

    return sections