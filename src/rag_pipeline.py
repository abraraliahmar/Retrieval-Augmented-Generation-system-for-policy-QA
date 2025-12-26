# pyright: reportMissingImports=false
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

def build_context(retrieved_docs):
    return "\n\n".join([doc.page_content for doc in retrieved_docs])

def answer_with_prompt_v1(context, question):
    prompt = f"""
You are an AI assistant answering questions about company policies.

STRICT RULES:
- Use ONLY the information provided in the context.
- Do NOT use prior knowledge or assumptions.
- If the answer is missing or incomplete, explicitly say so.
- Do NOT guess or hallucinate.

Answer format:
- Give a short direct answer.
- Use bullet points if helpful.
- Quote policy text if relevant.

Context:
{context}

Question:
{question}

Answer:
"""

    llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)


    response=llm.invoke(prompt)
    return response.content
