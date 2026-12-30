from config import db
from ingest import embed

def search(question):
    vector = embed(f"task: question answering | query: {question}")
    result = db.rpc("match_documents", {"query_embedding": vector, "match_count": 5}).execute()
    return result.data

if __name__ == "__main__":
    for row in search("Can I give back a shirt?"):
        print(round(row["similarity"], 2), row["source"], "-", row["content"])