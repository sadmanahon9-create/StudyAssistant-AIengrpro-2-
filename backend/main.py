from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from pydantic import BaseModel
from rag import build_index, search

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = genai.Client()
chunks, vectors = build_index()  # runs once at startup
print(len(chunks), "chunks ready")


class ChatRequest(BaseModel):
    question: str


@app.post("/chat")
def chat(req: ChatRequest):
    found = search(req.question, chunks, vectors)
    context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in found)

    prompt = (
        "Format the answer with short paragraphs and bullet points. Be concise.\n\n"
        f"Lecture notes excerpts:\n\n{context}\n\n"
        "Only use information from these excerpts. "
        "If the answer is not in them, say 'This is not in the notes.'\n\n"
        f"Question: {req.question}"
    )
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return {
        "answer": response.text,
        "sources": sorted({c["source"] for c in found}),
    }