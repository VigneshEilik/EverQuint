from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def search_documents(corpus, query, top_k=2):
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(corpus + [query])
    similarities = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
    ranked = similarities[0].argsort()[::-1][:top_k]
    return [corpus[i] for i in ranked]
