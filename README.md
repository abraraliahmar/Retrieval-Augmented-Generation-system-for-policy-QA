Retrieval-Augmented Generation (RAG) Policy Assistant
Project Overview:

This project implements a simple Retrieval-Augmented Generation (RAG) system for answering company policy–related questions.
The assistant retrieves relevant information from provided policy documents (Refund, Shipping, Cancellation) and generates grounded, accurate answers using a large language model, with explicit controls to avoid hallucinations.

The focus of this project is on:

1. Prompt engineering
2. Reliable retrieval
3. Hallucination avoidance
4. Clear evaluation and reasoning

-------------------------------------------------------------------------------------

Architecture Overview:
User Question
     ↓
Query Embedding
     ↓
Vector Store (Chroma – semantic similarity search)
     ↓
Top-k Relevant Policy Chunks
     ↓
Prompt + Retrieved Context
     ↓
LLM (GROQ)
     ↓
Grounded Answer OR Explicit Refusal

Key idea:
The language model is strictly constrained to answer only from retrieved policy text.

-------------------------------------------------------------------------------------

Setup Instructions
1. Clone the repository
git clone <your-repo-url>
cd rag-policy-assistant

2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows

3. Install dependencies
pip install -r requirements.txt

4. Set environment variables
Create a .env file in the project root:

GROQ_API_KEY=your_api_key_here

5. Run the application
python src/main.py

-------------------------------------------------------------------------------------

Data Preparation & Chunking Strategy:

Policy documents are loaded from plain text files and cleaned before processing.

Chunking Strategy:

Chunk size: 700 tokens
Overlap: 75 tokens

Rationale:
Policy documents contain dense, clause-based information. A medium-sized chunk ensures each chunk represents a coherent policy section, while overlap preserves semantic continuity across chunk boundaries. This balances retrieval precision and contextual completeness.

-------------------------------------------------------------------------------------

RAG Pipeline:
The RAG pipeline consists of the following steps:

1. Document Loading – Policy documents are read from disk.

2. Chunking – Documents are split into overlapping chunks.

3. Embedding Generation – Each chunk is converted into a semantic embedding.

4. Vector Storage – Embeddings are stored in a Chroma vector database.

5. Semantic Retrieval – Top-k most relevant chunks are retrieved for a query.

6. Context Injection – Retrieved chunks are passed to the LLM via a prompt.

7. Answer Generation – The LLM generates a grounded response or refusal.

-------------------------------------------------------------------------------------

Prompt Engineering:
Prompt engineering is the most critical part of this project.

Prompt Version 1 (Initial)
You are a company policy assistant.

Answer the question using ONLY the context below.
If the answer is not present, say:
"I could not find this information in the provided documents."

Context:
{context}

Question:
{question}

Answer:

Purpose:
Establishes basic grounding by instructing the model to rely only on retrieved context.


Prompt Version 2 (Improved)
You are an AI assistant answering questions about company policies.

STRICT RULES:
- Use ONLY the information provided in the context.
- Do NOT use prior knowledge or assumptions.
- If the answer is missing or incomplete, explicitly say so.
- Do NOT guess or hallucinate.

Answer format:
- Short direct answer
- Bullet points if applicable
- Quote relevant policy text when useful

Context:
{context}

Question:
{question}

Answer:

Why this is better:

1. Explicitly forbids hallucination
2. Enforces graceful handling of missing information
3. Produces more structured and readable answers
4. Improves reliability for partial and unanswerable questions

-------------------------------------------------------------------------------------

Evaluation:

A small evaluation set was manually created to test system behavior across different scenarios.

Evaluation Criteria:

1. Accuracy
2. Hallucination avoidance
3. Answer clarity
4. Correct refusal behavior

Evaluation Results:
Question	                               Expected Behavior	 Result           
How long does a refund take?	           Answer from policy	  ✅
Are shipping fees refundable?	            Correct answer	      ✅
Can I cancel after shipping?	            Correct answer	      ✅
Is international shipping refundable?	    Partial answer	      ⚠️
Do you offer student discounts?         	Explicit refusal	  ✅

Note:
Correct refusals are treated as successful behavior when information is not present in the documents.

-------------------------------------------------------------------------------------

Edge Case Handling:

1. No Relevant Documents Retrieved

If no relevant chunks are found, the system responds-
“No relevant policy information was found to answer this question.”

2. Out-of-Scope Questions

For questions outside the knowledge base, the model is explicitly instructed to refuse rather than guess.

This prevents hallucinations and maintains trustworthiness.

-------------------------------------------------------------------------------------

Trade-offs & Limitations:

1. Manual evaluation instead of automated metrics
2. Simple similarity-based retrieval (no reranking)
3. Small document set for demonstration purposes
4. CLI-based interaction (no UI)

These trade-offs were made to prioritize clarity, correctness, and reasoning.

-------------------------------------------------------------------------------------

Future Improvements:

With more time, the system could be enhanced by:

1. Adding a reranking step for improved retrieval accuracy
2. Introducing output schema validation (e.g., JSON)
3. Automating evaluation metrics (faithfulness, relevance)
4. Adding logging and tracing for observability
5. Supporting additional document formats and larger datasets

-------------------------------------------------------------------------------------

Submission Notes:

What I’m most proud of:
Designing prompt constraints that reliably ground LLM responses in retrieved context and gracefully handle missing information without hallucinations.

One thing I’d improve next:
Adding reranking and automated evaluation to further improve retrieval quality and answer faithfulness.