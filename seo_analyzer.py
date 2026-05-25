import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import pandas as pd

url = "https://tn.tunisiebooking.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "lxml")

# TITLE
title = soup.title.string if soup.title else "No title"

# META DESCRIPTION
meta_desc = ""
meta = soup.find("meta", attrs={"name": "description"})

if meta:
    meta_desc = meta.get("content", "")

# H1
h1_tags = [h1.get_text(strip=True) for h1 in soup.find_all("h1")]

# IMAGES SANS ALT
images = soup.find_all("img")

missing_alt = [
    img.get("src")
    for img in images
    if not img.get("alt")
]

# WORD COUNT
text = soup.get_text(separator=" ")
word_count = len(text.split())

# INTERNAL LINKS
internal_links = []

for link in soup.find_all("a", href=True):

    href = urljoin(url, link["href"])

    if urlparse(href).netloc == urlparse(url).netloc:
        internal_links.append(href)

# PRINT RESULTS
print("TITLE:", title)
print("META DESCRIPTION:", meta_desc)
print("H1 TAGS:", h1_tags)
print("WORD COUNT:", word_count)
print("IMAGES WITHOUT ALT:", len(missing_alt))
print("INTERNAL LINKS:", len(set(internal_links)))

# EXPORT CSV
data = [{
    "url": url,
    "title": title,
    "meta_description": meta_desc,
    "word_count": word_count,
    "missing_alt_images": len(missing_alt),
    "internal_links": len(set(internal_links))
}]

df = pd.DataFrame(data)

df.to_csv("seo_report.csv", index=False)

print("SEO report saved.")