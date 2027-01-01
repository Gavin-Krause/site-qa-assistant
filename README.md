# site-qa-assistant

A small question-answering assistant that answers questions about the Python tutorial docs, using retrieval-augmented generation (RAG) and a local LLM. Built in Python with AI guidance as a learning project.

## How it works
1. `crawler.py` downloads five pages of the Python tutorial and saves their text to `pages.json`.
2. `retrieve.py` splits the text into overlapping 150-word chunks and scores each chunk by how many of the question's keywords it contains.
3. `assistant.py` sends the top 3 chunks and the question to a local Llama model (via Ollama) with the instruction to answer only from that text, then prints the answer and the source URLs.

## Run it
1. Install [Ollama](https://ollama.com) and run `ollama pull llama3.2`
2. `pip install -r requirements.txt`
3. `python crawler.py`
4. `python assistant.py`

## Known limits
- Keyword matching misses synonyms ("add" vs "append").
- Next step: swap the scoring for embeddings.