import requests
from bs4 import BeautifulSoup

def analyze_page(url):

    try:

        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=5
        )

        soup = BeautifulSoup(response.text, "lxml")

        # TITLE
        title = soup.title.string.strip() if soup.title else ""

        # META
        meta = soup.find(
            "meta",
            attrs={"name": "description"}
        )

        meta_description = ""

        if meta:
            meta_description = meta.get("content", "")

        # H1
        h1_tags = soup.find_all("h1")

        # IMAGES
        images = soup.find_all("img")

        missing_alt = 0

        for img in images:
            if not img.get("alt"):
                missing_alt += 1

        # WORD COUNT
        text = soup.get_text(separator=" ")

        word_count = len(text.split())

        # SEO SCORE
        score = 100

        if len(title) < 30:
            score -= 10

        if not meta_description:
            score -= 15

        if len(h1_tags) == 0:
            score -= 15

        if missing_alt > 0:
            score -= 5

        return {
            "url": url,
            "title": title,
            "meta_description": meta_description,
            "h1_count": len(h1_tags),
            "missing_alt": missing_alt,
            "word_count": word_count,
            "seo_score": score
        }

    except Exception as e:

        return {
            "url": url,
            "error": str(e)
        }