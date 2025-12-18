def summarize(documents, max_length=100):
    combined = " ".join(documents)
    return combined[:max_length] + "..."
