try:
    import streamlit
    print("✅ streamlit installed")
except ImportError:
    print("❌ streamlit missing")

try:
    from sentence_transformers import SentenceTransformer
    print("✅ sentence-transformers installed")
except ImportError:
    print("❌ sentence-transformers missing")

try:
    import faiss
    print("✅ faiss installed")
except ImportError:
    print("❌ faiss missing")

print("All packages checked!")
