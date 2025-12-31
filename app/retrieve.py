import re
from typing import List, Tuple


def tokenize(text: str) -> set:
    """
    Lowercase, remove punctuation, split into words.
    """
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return set(text.split())


def score_chunk(query: str, chunk: str) -> int:
    """
    Simple lexical overlap score.
    """
    query_tokens = tokenize(query)
    chunk_tokens = tokenize(chunk)
    return len(query_tokens & chunk_tokens)


def retrieve(
    query: str,
    chunks: List[str],
    top_k: int = 3
) -> List[Tuple[str, int]]:
    """
    Returns top_k chunks with their scores.
    """
    scored = [
        (chunk, score_chunk(query, chunk))
        for chunk in chunks
    ]

    scored.sort(key=lambda x: x[1], reverse=True)

    # Drop zero-score chunks
    return [(c, s) for c, s in scored if s > 0][:top_k]