from src.generation.answer_generator import generate_answer

def interactive():
    print("Type your question (or 'exit'):")
    while True:
        q = input("Q> ").strip()
        if not q or q.lower() in ("exit", "quit"):
            break
        ans, retrieved = generate_answer(q, k=4)
        print("\n--- ANSWER ---\n")
        print(ans)
        print("\n--- SOURCES ---")
        for i, r in enumerate(retrieved, start=1):
            md = r["metadata"]
            print(f"[{i}] dist={r['distance']:.4f} type={md.get('type')} page/file={md.get('page') or md.get('file') or md.get('image')}")
        print("\n")

if __name__ == "__main__":
    interactive()
