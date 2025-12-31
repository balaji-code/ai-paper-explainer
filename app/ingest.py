def load_document(text: str, chunk_size: int = 300):
    """
    Splits a document into fixed-size chunks.
    """
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end

    return chunks


if __name__ == "__main__":
    sample_text = """Transformers use self-attention mechanisms
    to model relationships between tokens in a sequence.
    They outperform RNNs on long-range dependencies."""

    chunks = load_document(sample_text)
    for i, c in enumerate(chunks):
        print(f"Chunk {i+1}: {c}")