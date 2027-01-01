import json
import re


def load_pages(path="pages.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def chunk_text(text, chunk_size=150, overlap=30):
    words = text.split()
    chunks = []
    step = chunk_size - overlap
    for start in range(0, len(words), step):
        chunk_words = words[start:start + chunk_size]
        chunks.append(" ".join(chunk_words))
        if start + chunk_size >= len(words):
            break
    return chunks


def build_chunks(pages):
    all_chunks = []
    for page in pages:
        for chunk in chunk_text(page["text"]):
            all_chunks.append({"url": page["url"], "text": chunk})
    return all_chunks


STOPWORDS = {"the", "a", "an", "is", "are", "to", "of", "in", "how", "do",
             "does", "what", "i", "and", "or", "for", "on", "it", "with",
             "can", "you"}


def tokenize(text):
    return re.findall(r"[a-z0-9_]+", text.lower())


def score(question_words, chunk):
    chunk_words = set(tokenize(chunk))
    return sum(1 for word in question_words if word in chunk_words)


def top_chunks(question, chunks, k=3):
    question_words = [w for w in tokenize(question) if w not in STOPWORDS]
    scored = [(score(question_words, c["text"]), c) for c in chunks]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [c for s, c in scored[:k] if s > 0]


if __name__ == "__main__":
    pages = load_pages()
    chunks = build_chunks(pages)
    print(f"Built {len(chunks)} chunks")

    while True:
        question = input("\nAsk a question (press Enter to quit): ")
        if not question.strip():
            break
        for c in top_chunks(question, chunks):
            print("-", c["url"])
            print("  ", c["text"][:200], "...")