from config import client, db
from chunker import load_chunks

def embed(text):
    result = client.models.embed_content(
        model = "gemini-embedding-2",
        contents = text,
        config = {"output_dimensionality": 768}
    )
    return result.embeddings[0].values

if __name__ == "__main__":
    db.table("documents").delete().neq("id", 0).execute()

    for chunk in load_chunks():
        db.table("documents").insert({
                "source": chunk["source"],
                "content": chunk["content"],
                "embedding": embed(f"title: none | text: {chunk["content"]}")
            }).execute()
        print(f"Saved: {chunk["content"][:50]}")







