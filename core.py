# SAI Core - النواة الأساسية
# الإصدار: 0.1.0

from sentence_transformers import SentenceTransformer
import chromadb
from datetime import datetime

class SAICore:
    def __init__(self):
        print("🚀 تشغيل SAI Core...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.client = chromadb.Client()
        self.memory = self.client.create_collection("sai_memory")
        print("✅ النواة جاهزة")

    def remember(self, text: str, source: str = "user"):
        """حفظ المعلومة في الذاكرة"""
        vector = self.model.encode(text).tolist()
        self.memory.add(
            documents=[text],
            embeddings=[vector],
            ids=[f"{source}_{datetime.now().timestamp()}"],
            metadatas=[{"source": source, "time": str(datetime.now())}]
        )
        print(f"💾 تم الحفظ: {text[:50]}...")

    def recall(self, query: str, n=3):
        """استرجاع المعلومات بالمعنى"""
        vector = self.model.encode(query).tolist()
        results = self.memory.query(
            query_embeddings=[vector],
            n_results=n
        )
        return results['documents'][0]

    def think(self, query: str):
        """البحث في الذاكرة والإجابة"""
        memories = self.recall(query)
        print(f"\n🧠 السؤال: {query}")
        print(f"📚 ما وجدته في الذاكرة:")
        for i, m in enumerate(memories, 1):
            print(f"  {i}. {m}")
        return memories


# --- تجربة النواة ---
if __name__ == "__main__":
    sai = SAICore()

    # نعلمها معلومات
    sai.remember("فاتورة كهرباء شهر مارس 2025 بقيمة 5000 دج", source="محاسبة")
    sai.remember("اجتماع مع مورد القماش يوم الخميس", source="جدول")
    sai.remember("مبيعات المحل هذا الأسبوع 87000 دج", source="مبيعات")

    # نسألها
    sai.think("كم كانت مبيعاتنا؟")
    sai.think("ما هي الفواتير المدفوعة؟")