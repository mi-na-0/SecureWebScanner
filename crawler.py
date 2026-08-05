import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def crawl(session, url):
    """
    Crawl the target page and return links and forms.
    """

    try:
        response = session.get(url, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")

        links = []
        forms = soup.find_all("form")

        for tag in soup.find_all("a", href=True):
            full_url = urljoin(url, tag["href"])

            if full_url not in links:
                links.append(full_url)

        return {
            "links": links,
            "forms": forms
        }

    except Exception as e:
        print(f"[!] Error: {e}")

        return {
            "links": [],
            "forms": []
        }