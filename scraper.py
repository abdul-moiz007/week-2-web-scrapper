import requests
from bs4 import BeautifulSoup
from utils import clean_text

def scrape_forum(base_url):
    all_data = []
    seen = set()
    page = 1

    while True:
        url = f"{base_url}{page}/"
        print(f"Scraping Page {page}...")

        response = requests.get(url)

        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        posts = soup.find_all("div", class_="quote")

        if not posts:
            break

        for post in posts:
            text_tag = post.find("span", class_="text")
            author_tag = post.find("small", class_="author")

            text = clean_text(text_tag)
            author = clean_text(author_tag)

            if text not in seen:
                seen.add(text)
                all_data.append({
                    "Text": text,
                    "Author": author,
                    "Page": page
                })

        page += 1

    return all_data