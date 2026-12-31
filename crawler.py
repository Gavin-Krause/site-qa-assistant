import json
import time

import requests
from bs4 import BeautifulSoup

URLS = [
    "https://docs.python.org/3/tutorial/introduction.html",
    "https://docs.python.org/3/tutorial/controlflow.html",
    "https://docs.python.org/3/tutorial/datastructures.html",
    "https://docs.python.org/3/tutorial/modules.html",
    "https://docs.python.org/3/tutorial/errors.html",
]


def fetch_page_text(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")

    main = soup.find(attrs={"role": "main"})
    if main is None:
        main = soup
    for link in main.select("a.headerlink"):
        link.decompose()
    return main.get_text(separator=" ", strip=True)


def crawl(urls):
    pages = []
    for url in urls:
        print(f"Fetching {url}")
        text = fetch_page_text(url)
        pages.append({"url": url, "text": text})
        time.sleep(1)
    return pages


if __name__ == "__main__":
    pages = crawl(URLS)
    with open("pages.json", "w", encoding="utf-8") as f:
        json.dump(pages, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(pages)} pages to pages.json")