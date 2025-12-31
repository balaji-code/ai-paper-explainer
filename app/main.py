from retrieve import retrieve

chunks = [
    "Transformers use self-attention mechanisms to model relationships between tokens.",
    "They outperform RNNs on long-range dependencies.",
    "Quantization reduces model precision to improve inference speed.",
]

query = "What is reinforcement learning from human feedback?"

results = retrieve(query, chunks)

print(f"\nQuestion: {query}")
print("\nRetrieval results:")
for chunk, score in results:
    print(f"[score={score}] {chunk}")


if not results:
    print("No relevant context found.")
    print("→ I don't know")