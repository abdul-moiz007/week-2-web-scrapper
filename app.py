import pandas as pd
from scraper import scrape_forum

def main():
    base_url = "https://quotes.toscrape.com/page/"
    
    print("Starting crawler...")
    
    data = scrape_forum(base_url)

    df = pd.DataFrame(data)
    df.to_csv("data/posts.csv", index=False)

    print("✅ Data saved in data/posts.csv")

if __name__ == "__main__":
    main()