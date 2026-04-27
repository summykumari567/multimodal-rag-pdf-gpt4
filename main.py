from ingest import ingest_pdf
from retriever import SimpleVectorStore

def main():
    vector_store = SimpleVectorStore()

    # Step 1: ingest PDF
    ingest_pdf("sample.pdf", vector_store)

    # Step 2: query
    query = "What does the chart show?"
    results = vector_store.search(query)

    for r in results:
        print(f"Page {r['page']}:")
        print(r["content"])
        print("-" * 50)

if __name__ == "__main__":
    main()