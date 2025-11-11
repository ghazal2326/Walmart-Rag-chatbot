import json
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import os
from typing import List, Dict, Tuple

class WalmartRAGSystem:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.documents = []
        self.embeddings = None
        
    def load_data(self, data_path: str):
        """Load Walmart FAQ data"""
        with open(data_path, 'r') as f:
            data = json.load(f)
        
        self.documents = []
        for faq in data['faqs']:
            self.documents.append({
                'question': faq['question'],
                'answer': faq['answer'],
                'content': f"Q: {faq['question']} A: {faq['answer']}"
            })
        
        print(f"Loaded {len(self.documents)} FAQs")
    
    def build_index(self):
        """Build FAISS index from documents"""
        if not self.documents:
            raise ValueError("No documents loaded. Call load_data() first.")
        
        # Create embeddings
        texts = [doc['content'] for doc in self.documents]
        self.embeddings = self.model.encode(texts, normalize_embeddings=True)
        
        # Create FAISS index
        dimension = self.embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity
        self.index.add(self.embeddings.astype('float32'))
        
        print(f"Built index with {self.index.ntotal} documents")
    
    def search(self, query: str, k: int = 3) -> List[Dict]:
        """Search for similar documents"""
        if self.index is None:
            raise ValueError("Index not built. Call build_index() first.")
        
        # Encode query
        query_embedding = self.model.encode([query], normalize_embeddings=True)
        
        # Search
        scores, indices = self.index.search(query_embedding.astype('float32'), k)
        
        # Prepare results
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.documents):
                results.append({
                    'document': self.documents[idx],
                    'score': float(score)
                })
        
        return results
    
    def get_answer(self, query: str) -> Tuple[str, List[Dict]]:
        """Get answer for user query"""
        results = self.search(query)
        
        if not results:
            return "I'm sorry, I couldn't find information about that. Please contact Walmart customer service for assistance.", []
        
        # Use the top result
        best_match = results[0]
        answer = best_match['document']['answer']
        
        # Add context about the source
        formatted_answer = f"{answer}\n\n(Source: Walmart FAQ - {best_match['document']['question']})"
        
        return formatted_answer, results

# Initialize the RAG system
rag_system = WalmartRAGSystem()
rag_system.load_data('data/walmart_faqs.json')
rag_system.build_index()