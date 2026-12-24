import pickle
import time
from pathlib import Path

import numpy as np
from docx import Document
from google import genai
from google.genai import types
from pptx import Presentation
from pypdf import PdfReader

client = genai.Client()  # reads GEMINI_API_KEY
EMBED_MODEL = "gemini-embedding-001"
CACHE = Path("index_cache.pkl")


def load_files():
    files = []
    for f in Path("notes").glob("*.docx"):
        doc = Document(f)
        files.append((f.name, "\n".join(p.text for p in doc.paragraphs)))
    for f in Path("notes").glob("*.pptx"):
        prs = Presentation(f)
        text = ""
        for slide in prs.slides:
            for shape in slide.shapes:
                if shape.has_text_frame:
                    text += shape.text_frame.text + "\n"
        files.append((f.name, text))
    for f in Path("notes").glob("*.pdf"):
        reader = PdfReader(f)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        files.append((f.name, text))
    return files


def split_text(text, size=1000, overlap=100):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks


def build_chunks():
    chunks = []
    for name, text in load_files():
        for piece in split_text(text):
            if piece.strip():
                chunks.append({"source": name, "text": piece})
    return chunks


def embed(texts, task):
    vectors = []
    step = 90
    for i in range(0, len(texts), step):
        batch = texts[i:i + step]
        while True:
            try:
                result = client.models.embed_content(
                    model=EMBED_MODEL,
                    contents=batch,
                    config=types.EmbedContentConfig(task_type=task),
                )
                break
            except Exception as e:
                if "429" in str(e):
                    print("Rate limit hit, waiting 60s...")
                    time.sleep(60)
                else:
                    raise
        vectors.extend(e.values for e in result.embeddings)
        if i + step < len(texts):
            print(f"Embedded {i + step}/{len(texts)} chunks, waiting 60s...")
            time.sleep(60)
    return np.array(vectors)


def build_index():
    if CACHE.exists():
        with open(CACHE, "rb") as f:
            return pickle.load(f)

    chunks = build_chunks()
    if not chunks:
        raise SystemExit("No files found in backend/notes.")
    vectors = embed([c["text"] for c in chunks], "RETRIEVAL_DOCUMENT")
    vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)

    with open(CACHE, "wb") as f:
        pickle.dump((chunks, vectors), f)
    return chunks, vectors


def search(question, chunks, vectors, k=4):
    q = embed([question], "RETRIEVAL_QUERY")[0]
    q = q / np.linalg.norm(q)
    scores = vectors @ q
    top = np.argsort(scores)[::-1][:k]
    return [chunks[i] for i in top]