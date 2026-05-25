
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

visited = set()

def crawl_website(start_url):

    to_visit = [start_url]

    while to_visit:

        url = to_visit.pop()

        if url in visited:
            continue

        visited.add(url)

        try:
            response = requests.get(
                url,
                timeout=5,
                headers={
                    "User-Agent": "Mozilla/5.0"
                }
            )

            if response.status_code != 200:
                continue

            soup = BeautifulSoup(response.text, "lxml")

            print("Crawling:", url)

            for link in soup.find_all("a", href=True):

                full_url = urljoin(url, link["href"])

                if (
                    urlparse(full_url).netloc ==
                    urlparse(start_url).netloc
                ):

                    if full_url not in visited:
                        to_visit.append(full_url)

        except Exception as e:
            print("ERROR:", e)

    return list(visited)