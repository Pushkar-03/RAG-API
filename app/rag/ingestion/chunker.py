def chunk_section(section, chunk_size=1000):
    content = section["content"]
    chunks = []

    if len(content) <= chunk_size:
        chunks.append({
            **section,
            "chunk_index": 0
        })
    else:
        for i in range(0, len(content), chunk_size):
            chunk_text = content[i:i+chunk_size]

            chunks.append({**section,"chunk_index": i // chunk_size,"content": chunk_text})

    return chunks