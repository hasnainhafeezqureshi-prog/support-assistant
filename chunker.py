from pathlib import Path

def load_chunks():
    chunks = []
    for file in Path("docs").glob("*.md"):
        parts = file.read_text(encoding="utf-8").split("\n\n")
        title = parts[0].replace("#","").strip()
        for part in parts[1:]:
            if part.strip():
                chunks.append({"source": file.name, "content": f"{title}: {part.strip()}"})
    return chunks

if __name__ == "__main__":
    chunks = load_chunks()
    for chunk in chunks:
        print(chunk)
    print(f"Number of chunks: {len(chunks)}")