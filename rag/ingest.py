from pathlib import Path
from pypdf import PdfReader
from tqdm import tqdm
from chunker import chunk_documents
...


def read_pdf(file_path: Path) -> str:
    reader = PdfReader(file_path)
    text = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text.append(page_text)
    return "\n".join(text)

def load_documents(data_dir: str):
    documents = []

    for category in ["trading_docs", "company_reports", "market_news"]:
        folder = Path(data_dir) / category
        if not folder.exists():
            continue

        for pdf_file in tqdm(folder.glob("*.pdf"), desc=f"Loading {category}"):
            text = read_pdf(pdf_file)
            documents.append({
                "text": text,
                "metadata": {
                    "source": pdf_file.name,
                    "category": category
                }
            })

    return documents
docs = load_documents("data")
chunks = chunk_documents(docs)
print(f"Total chunks: {len(chunks)}")
print(chunks[0]["metadata"])
print(chunks[0]["text"][:300])
if __name__ == "__main__":
    docs = load_documents("data")
    print(f"Loaded {len(docs)} documents")
