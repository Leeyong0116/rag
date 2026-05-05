from pathlib import Path

def load_documents(folder="docs"):
    document = []

    for file_path in Path(folder).glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")

        document.append({
            "source": file_path.name,
            "text": text
        })      

    return document



def chunk_text(text, chunk_size=300, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk)

        start = end - overlap

    return chunks


docs = load_documents()

all_chunks = []

for doc in docs:
    chunks = chunk_text(doc["text"])

    for i, chunk in enumerate(chunks):
        all_chunks.append({
            "source": doc["source"],
            "chunk_id": i,
            "text": chunk
        })

for chunk in all_chunks:
    print(f"{chunk['source']} [{chunk['chunk_id']}]: {chunk['text']}")
