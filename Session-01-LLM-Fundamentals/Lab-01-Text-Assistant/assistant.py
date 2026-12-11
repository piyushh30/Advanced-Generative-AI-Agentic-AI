"""Offline mini assistant: answer from supplied text and summarize it.

This is a teaching demo, not an LLM. It uses simple word overlap so students
can understand the input/context/output flow before connecting a model API.
"""
import re
from collections import Counter

def words(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z0-9']+", text.lower())

def summarize(text: str, sentence_count: int = 2) -> str:
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    if len(sentences) <= sentence_count:
        return text.strip()
    frequencies = Counter(words(text))
    scored = []
    for index, sentence in enumerate(sentences):
        tokens = words(sentence)
        score = sum(frequencies[token] for token in tokens) / max(len(tokens), 1)
        scored.append((score, index, sentence))
    chosen = sorted(scored, reverse=True)[:sentence_count]
    return " ".join(item[2] for item in sorted(chosen, key=lambda item: item[1]))

def answer_from_context(question: str, context: str) -> str:
    sentences = re.split(r"(?<=[.!?])\s+", context.strip())
    q_terms = set(words(question))
    ranked = sorted(
        ((len(q_terms & set(words(sentence))), sentence) for sentence in sentences),
        reverse=True,
    )
    if not ranked or ranked[0][0] == 0:
        return "I cannot find an answer in the supplied text. Please provide more context."
    return ranked[0][1]

if __name__ == "__main__":
    notes = (
        "A large language model processes text as tokens. "
        "A context window is the amount of input and output the model can consider. "
        "Temperature controls the randomness of token selection. "
        "Model responses can contain hallucinations and should be checked."
    )
    print("SUMMARY:", summarize(notes))
    question = input("\nAsk a question about the notes: ")
    print("ANSWER:", answer_from_context(question, notes))
