# Session 03 – Retrieval-Augmented Generation (RAG)

## Topics from the syllabus
Why RAG is needed and standalone LLM limitations; RAG architecture; PDF, DOCX, TXT and web ingestion; extraction and cleaning; fixed-size, recursive and semantic chunking; embeddings; FAISS, ChromaDB and Pinecone concepts; similarity search and top-k retrieval; context construction and generation; metadata filters and citations; evaluation of relevance, faithfulness and retrieval.

## 30-minute teaching flow
- 0–5 min: Knowledge cutoff and private-document problem.
- 5–10 min: Ingestion → chunking → embeddings → vector store.
- 10–17 min: Retrieval, top-k and similarity.
- 17–22 min: Grounded answer and source references.
- 22–27 min: Chunk-size trade-offs and evaluation.
- 27–30 min: Privacy and failure cases.

## Practical challenge
Build a University Knowledge Assistant over university policies, placement guidelines or course material. Use only documents you are permitted to share.

## Knowledge check
1. What problem does RAG address?
2. Why split documents into chunks?
3. What is an embedding?
4. What does top-k mean?
5. How can source references help verify an answer?
