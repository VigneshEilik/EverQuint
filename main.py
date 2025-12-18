from preprocess import clean_text
from search import search_documents
from summarize import summarize

def run_rag(query):
    with open("data/corpus.txt") as f:
        corpus = [clean_text(line.strip()) for line in f if line.strip()]

    query = clean_text(query)
    docs = search_documents(corpus, query)
    summary = summarize(docs)

    return {
        "query": query,
        "documents": docs,
        "summary": summary
    }


if __name__ == "__main__":
    result = run_rag("What is retrieval augmented generation?")
    print(result)
