"""Small retrieval-only demo using TF-IDF.

This demonstrates document chunks and top-k retrieval. It does not call an
LLM and therefore does not generate an answer; students can add generation
after inspecting the retrieved evidence.
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

CHUNKS = [
    {"source": "placement_policy.txt", "text": "Students should keep their placement profile updated with current contact details and academic information."},
    {"source": "internship_guide.txt", "text": "Internship applications should include a tailored resume and a short statement explaining relevant skills."},
    {"source": "interview_handbook.txt", "text": "Technical interviews may include problem solving, programming fundamentals, and discussion of projects."},
    {"source": "career_services.txt", "text": "Career services can help students review resumes and practice interview communication."},
]

def retrieve(question: str, top_k: int = 2) -> list[dict]:
    corpus = [item["text"] for item in CHUNKS]
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(corpus + [question])
    scores = cosine_similarity(matrix[-1], matrix[:-1]).ravel()
    indices = scores.argsort()[::-1][:top_k]
    return [
        {"score": round(float(scores[i]), 3), **CHUNKS[i]}
        for i in indices if scores[i] > 0
    ]

if __name__ == "__main__":
    query = input("Ask the university knowledge demo: ")
    results = retrieve(query)
    if not results:
        print("No relevant passages found. Try a more specific question.")
    for result in results:
        print(f"\n[{result['source']}] score={result['score']}")
        print(result["text"])
