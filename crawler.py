import requests
from bs4 import BeautifulSoup

def extract_text_from_url(url: str) -> dict:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unwanted sections
    for tag in soup(["script", "style", "header", "footer", "nav", "aside"]):
        tag.decompose()

    title = soup.title.string if soup.title else "No Title"

    text = soup.get_text(separator=" ")
    text = " ".join(text.split())  # normalize spaces

    if not text.strip():
        raise ValueError("No meaningful content found")

    return {
        "url": url,
        "title": title,
        "text": text
    }
