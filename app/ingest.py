from pathlib import Path
import chromadb
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
from app.config import settings

client = chromadb.PersistentClient(path=settings.chroma_path)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.chunk_size,
    chunk_overlap=settings.chunk_overlap,
)

# We define the embedding function once here so it's ready
embedding_fn = SentenceTransformerEmbeddingFunction()

def extract_pdf(file_path: Path):
    reader = PdfReader(str(file_path))
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            yield i, text

def ingest_file(file_path: Path, subject: str):
    # Use the embedding function here
    collection = client.get_or_create_collection(
        name=f"subject_{subject}",
        embedding_function=embedding_fn
    )

    if file_path.suffix.lower() == ".pdf":
        pages = extract_pdf(file_path)
    else:
        print(f"Skipping unsupported file: {file_path.name}")
        return

    documents, metadatas, ids = [], [], []

    for page_num, page_text in pages:
        chunks = splitter.split_text(page_text)
        for i, chunk in enumerate(chunks):
            documents.append(chunk)
            metadatas.append({
                "subject": subject,
                "source": file_path.name,
                "page": page_num,
            })
            ids.append(f"{subject}_{file_path.stem}_p{page_num}_c{i}")

    if not documents:
        print(f"No extractable text in {file_path.name}")
        return

    collection.add(documents=documents, metadatas=metadatas, ids=ids)
    print(f"✅ {subject}/{file_path.name}: {len(documents)} chunks indexed")

def ingest_all():
    data_dir = Path(settings.data_path)
    subjects = [d for d in data_dir.iterdir() if d.is_dir()]
    for subject_dir in subjects:
        subject = subject_dir.name
        print(f"\n📚 Processing subject: {subject}")
        for file_path in subject_dir.iterdir():
            if file_path.is_file():
                ingest_file(file_path, subject)

    print("\n🎉 Ingestion complete")

if __name__ == "__main__":
    ingest_all()