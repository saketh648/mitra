# app/memory/store.py
import lancedb
import pandas as pd
from sentence_transformers import SentenceTransformer
import os

class MitraMemory:
    def __init__(self, db_path="data/mitra_memory"):
        # Initialize the local database
        self.db = lancedb.connect(db_path)
        
        # Using the same model you used in Talk2DB for consistency
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        
        # Create table if it doesn't exist
        if "conversations" not in self.db.table_names():
            self.db.create_table("conversations", data=[
                {"vector": self.model.encode("Initial memory").tolist(), 
                 "text": "Hello Saketh, I am Mitra.", 
                 "category": "system",
                 "timestamp": "2026-02-05"}
            ])
        self.table = self.db.open_table("conversations")

    def remember(self, text, category="chat"):
        """Save a new memory."""
        vector = self.model.encode(text).tolist()
        self.table.add([{"vector": vector, "text": text, "category": category}])

    def recall(self, query, top_k=3):
        """Search past memories (RAG)."""
        query_vector = self.model.encode(query).tolist()
        results = self.table.search(query_vector).limit(top_k).to_list()
        return [res["text"] for res in results]

# Global instance for Mitra
memory = MitraMemory()