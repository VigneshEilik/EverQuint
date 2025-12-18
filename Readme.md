# RAG: Document Search & Summarization

## Overview
This project implements a Retrieval-Augmented Generation (RAG) system combining
TF-IDF based search with LLM-ready summarization.

## Components
- Preprocessing: Text cleaning
- Search: TF-IDF + cosine similarity
- Summarization: LLM-stub (easily replaceable)
- Evaluation: Retrieval accuracy

## How to Run
pip install scikit-learn
python main.py

## Evaluation
Search relevance is measured by checking if the expected document is retrieved.

## Scalability
- Replace TF-IDF with FAISS or vector DB
- Use embeddings for semantic search
- Cache frequent queries

## Improvements
- Add real LLM summarization
- Add ROUGE score evaluation
- Add UI with Streamlit
