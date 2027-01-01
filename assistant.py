import ollama

from retrieve import load_pages, build_chunks, top_chunks

MODEL = "llama3.2"   # same name as in test_ollama.py


def build_prompt(question, chunks):
    context = "\n\n".join(c["text"] for c in chunks)
    return (
        "Answer the question using only the text below. "
        "If the answer is not in the text, say you don't know.\n\n"
        f"TEXT:\n{context}\n\n"
        f"QUESTION: {question}"
    )


def ask(question, chunks):
    found = top_chunks(question, chunks)
    if not found:
        return "I couldn't find anything about that in the docs.", []

    prompt = build_prompt(question, found)
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    answer = response["message"]["content"]
    sources = sorted(set(c["url"] for c in found))
    return answer, sources


if __name__ == "__main__":
    chunks = build_chunks(load_pages())
    print(f"Loaded {len(chunks)} chunks")

    while True:
        question = input("\nAsk a question (press Enter to quit): ")
        if not question.strip():
            break
        answer, sources = ask(question, chunks)
        print("\n" + answer)
        if sources:
            print("\nSources:")
            for url in sources:
                print("-", url)