# SAI Core - الذاكرة الدائمة
import chromadb
from sentence_transformers import SentenceTransformer
from datetime import datetime
import os

class MemoryStore:
    def __init__(self):
        # حفظ البيانات على القرص بدل الرام
        db_path = os.path.join(os.path.dirname(__file__), "data", "memory_db")
        self.client = chromadb.PersistentClient(path=db_path)
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.memory = self.client.get_or_create_collection("sai_memory")
        print(f"💾 الذاكرة الدائمة جاهزة — {self.count()} معلومة محفوظة")

    def remember(self, text: str, source: str = "user"):
        vector = self.model.encode(text).tolist()
        entry_id = f"{source}_{datetime.now().timestamp()}"
        self.memory.add(
            documents=[text],
            embeddings=[vector],
            ids=[entry_id],
            metadatas=[{
                "source": source,
                "time": str(datetime.now())
            }]
        )
        return entry_id

    def recall(self, query: str, n: int = 3):
        vector = self.model.encode(query).tolist()
        results = self.memory.query(
            query_embeddings=[vector],
            n_results=n
        )
        items = []
        for doc, meta in zip(results['documents'][0], results['metadatas'][0]):
            items.append({
                "text": doc,
                "source": meta["source"],
                "time": meta["time"]
            })
        return items

    def count(self):
        return self.memory.count()

    def all(self):
        return self.memory.get()