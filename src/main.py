from load_docs import load_policy_documents
from chunking import chunk_documents
from vector_db import create_vector_store, retrieve_relevant_chunks
from rag_pipeline import build_context, answer_with_prompt_v1

docs = load_policy_documents(r"C:\Users\Afreen\Desktop\Company_policy_agent\Data")
chunks = chunk_documents(docs)
vector_store = create_vector_store(chunks)


question = "When can I expect my parcel?"

retrieved = retrieve_relevant_chunks(vector_store, question)
context = build_context(retrieved)

answer = answer_with_prompt_v1(context, question)

print("Answer:\n")
print(answer)



