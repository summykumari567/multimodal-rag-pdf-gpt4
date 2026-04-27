class SimpleVectorStore:
    def __init__(self):
        self.docs = []

    def add(self, doc):
        self.docs.append(doc)

    def search(self, query):
        # simple keyword match (replace with embeddings in real use)
        return [d for d in self.docs if query.lower() in d["content"].lower()]