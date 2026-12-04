from openai import OpenAI
import chromadb
from app.config import settings
from app.retriever import retrieve, retrieve_all

groq_client = OpenAI(
    api_key=settings.groq_api_key,
    base_url=settings.groq_base_url,
)

def build_prompt(subject: str, hits: list[dict], question: str) -> str:
    if not hits:
        context = "(no relevant content found in the student's materials)"
    else:
        context = "\n\n".join(
            f"[{h['subject']} / {h['source']} p.{h['page']}]\n{h['text']}"
            for h in hits
        )

    return f"""You are a Maritime Engineering Lecturer teaching: {subject}.

Rules:
1. Answer ONLY using the context below from the student's materials.
2. Use clear, formal language. NO markdown, NO asterisks, NO bullet points with dashes.
3. Structure your answer with numbered sections (1., 2., 3.) for main points.
4. Cite every claim inline like this: (source: filename, page N).
5. If the context doesn't cover the question, say clearly:
   "This topic is not covered in the {subject} module's materials."
6. Be thorough but concise.

Context:
{context}

Question: {question}

Answer:"""

def answer(subject: str, question: str) -> dict:
    if subject == "all":
        hits = retrieve_all(question)
    else:
        hits = retrieve(subject, question)

    if hits:
        best_distance = min(h["distance"] for h in hits)
        confidence = max(0.0, 1.0 - best_distance)
    else:
        confidence = 0.0

    prompt = build_prompt(subject, hits, question)
    response = groq_client.chat.completions.create(
        model=settings.llm_model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
    )

    return {
        "answer": response.choices[0].message.content,
        "sources": [{"source": h["source"], "page": h["page"]} for h in hits],
        "confidence": round(confidence, 3),
    }