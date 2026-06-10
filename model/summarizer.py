import re
from sklearn.feature_extraction.text import TfidfVectorizer
from fuzzywuzzy import fuzz


def summarize_text(text):

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    if len(sentences) <= 1:
        return {
            "summary": text,
            "similarity": 100,
            "quality_score": 95,
            "original_words": len(text.split()),
            "summary_words": len(text.split()),
            "compression_ratio": 100
        }

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(sentences)

    scores = tfidf_matrix.sum(axis=1).A1

    ranked_sentences = sorted(
        zip(scores, sentences),
        reverse=True
    )

    top_n = max(2, len(sentences) // 3)

    selected_sentences = [
        sentence
        for score, sentence in ranked_sentences[:top_n]
    ]

    selected_sentences = sorted(
        selected_sentences,
        key=lambda x: sentences.index(x)
    )

    summary = ""

    for sentence in selected_sentences:
        summary += f"• {sentence.strip()}\n\n"

    original_words = len(text.split())
    summary_words = len(summary.split())

    compression_ratio = round(
        (summary_words / original_words) * 100,
        2
    )

    similarity = fuzz.token_set_ratio(text, summary)

    quality_score = round(similarity * 0.95, 2)

    return {
        "summary": summary,
        "similarity": similarity,
        "quality_score": quality_score,
        "original_words": original_words,
        "summary_words": summary_words,
        "compression_ratio": compression_ratio
    }