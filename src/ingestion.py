from pathlib import Path
import re

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

def load_documents():
    documents = []

    for file_path in sorted(DATA_DIR.glob("*.md")):
        content = file_path.read_text(
            encoding="utf-8"

        )
        documents.append({
            "source":file_path.name,
            "content":content
        })
    return documents
def chunk_documents(documents):
    chunks= []

    for document in documents:

        sections = re.split(
            r"(?m)^## ",
            document["content"]
        )
        header = sections[0].strip()

        print(f"Processing: {document['source']}")
        print(f"Sections detected: {len(sections) -1}")

        for section in sections[1:]:
            section = section.strip()

            if not section:
                continue
            chunks.append({
                "source": document["source"],
                "content":header + "\n\n## " + section
            })
    return chunks

def main():
    documents = load_documents()

    print(f"Documents loaded: {len(documents)}")

    chunks = chunk_documents(documents)
    print(f"Chunks generated: {len(chunks)}")
    for index, chunk in enumerate(chunks, start=1):
        print(f"\n--- Chunk {index} ---")
        print(f"Source: {chunk["source"]}")
        print(chunk["content"])

if __name__ == "__main__":
    main()
