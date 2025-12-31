AI Paper / Blog Explainer (From First Principles)

Overview

This project is a from-scratch implementation of a Retrieval-Augmented Generation (RAG) system, built step by step from first principles, without relying on heavy frameworks (LangChain, LlamaIndex, etc.).

The goal is not to build a flashy demo quickly, but to deeply understand:
	•	How retrieval actually works
	•	Why hallucinations happen
	•	How real AI systems decide when to answer and when to say “I don’t know”
	•	How to build safe, grounded AI applications incrementally

This repository currently implements Step 1: Deterministic Ingestion and Retrieval — the foundation of any reliable RAG system.

Project Philosophy

Most RAG tutorials:
	•	Hide logic inside frameworks
	•	Jump straight to embeddings and LLMs
	•	Produce systems that appear to work but fail silently

This project takes the opposite approach:
	•	✅ Explicit logic
	•	✅ Deterministic behavior
	•	✅ Small, inspectable components
	•	✅ Safety-first defaults ("I don't know" is the baseline)

Every step is committed and versioned, so the learning path is reproducible.

Current Capabilities (Step 1)

✔ Ingestion
	•	Text documents are manually chunked
	•	Each chunk is stored as a simple unit of knowledge
	•	No embeddings, no vector DBs yet

✔ Retrieval
	•	Query → chunk matching via lexical overlap
	•	Each chunk receives a score
	•	Higher score = more relevant to the query

✔ Safety Default
	•	If no relevant chunks are retrieved → system returns:

       I don't know

Project Structure

 app/
├── ingest.py       # Ingests raw text into chunks
├── retrieval.py    # Scores chunks against a query (lexical overlap)
├── main.py         # Runs ingestion + retrieval + final decision
├── README.md       # Project documentation

How It Works (Conceptually)

1. Ingestion (ingest.py)

Think of ingestion like cutting a textbook into index cards.

Each chunk:
	•	Contains a small, coherent idea
	•	Can be independently evaluated for relevance

No magic happens here — just controlled preprocessing.

2. Retrieval (retrieval.py)

Retrieval acts like a filter.
	•	The question is compared against each chunk
	•	Overlapping words increase the chunk’s score
	•	Chunks with score 0 are ignored

This is not embeddings — it’s a transparent baseline you can reason about.

3. Decision (main.py)

This is where safety begins.

Logic:
	•	If retrieved chunks exist → show them
	•	If zero chunks match → return:
       I don't know

This prevents hallucination before any LLM is involved

Roadmap

Planned, incremental steps:
	1.	✅ Deterministic ingestion & retrieval (current)
	2.	🔜 Controlled answer assembly (no hallucination)
	3.	🔜 Claim-level answerability checks
	4.	🔜 Claim contradiction detection
	5.	🔜 Claim pruning & selective synthesis
	6.	🔜 LLM-based generation (gated, grounded)
	7.	🔜 RAG evaluation (faithfulness, coverage)
	8.	🔜 UI for AI paper/blog explanation

Each step will be committed separately.

