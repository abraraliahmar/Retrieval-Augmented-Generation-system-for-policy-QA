# pyright: reportMissingImports=false
from langchain_huggingface import HuggingFaceEmbeddings
import os
os.environ["ANONYMIZED_TELEMETRY"] = "False"
from langchain_community.vectorstores import Chroma

def create_vector_store(chunks, persist_directory="chroma_db"):
    texts = [chunk["text"] for chunk in chunks]
    metadatas = [{"source": chunk["source"]} for chunk in chunks]

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
        persist_directory=persist_directory
    )

    
    return vector_store

def retrieve_relevant_chunks(vector_store, query, k=5):
    results = vector_store.similarity_search(query, k=k)
    return results
