import requests
from bs4 import BeautifulSoup

url = "https://docs.python.org/3/tutorial/introduction.html"

response = requests.get(url,timeout=10)
soup = BeautifulSoup(response.text, "html.parser")

text = soup.get_text(separator=" ", strip=True)
print(text[:500])