# Web Scraper Project

## 📋 Project Overview

This is a **web scraping project** built in Python that automatically crawls and extracts quotes from the [Quotes to Scrape](https://quotes.toscrape.com/) website. The project collects quotes along with their authors and page numbers, then stores the data in a CSV file for further analysis.

---

## 🎯 Project Functionality

The project consists of three main components:

1. **Web Crawling**: Automatically navigates through multiple pages of a website
2. **Data Extraction**: Extracts specific information (quotes and authors) from HTML content
3. **Data Storage**: Saves the collected data to a CSV file

### Key Features:
- ✅ Multi-page crawling with automatic pagination
- ✅ Duplicate detection to prevent redundant data
- ✅ Error handling for network issues
- ✅ Data cleaning and extraction
- ✅ CSV export functionality

---

## 🛠️ How Web Scraping Works

Web scraping is the automated process of extracting data from websites. Here's how this project does it:

### **Steps Involved:**

1. **Sending HTTP Requests**: The scraper sends HTTP requests to the target website to fetch the HTML content
2. **Parsing HTML**: Using BeautifulSoup, the HTML is parsed and converted into a structured format
3. **Locating Elements**: CSS selectors and HTML tags are used to find specific data elements
4. **Extracting Data**: The required information (text, author) is extracted from the identified elements
5. **Cleaning Data**: Raw text is cleaned and processed to remove extra whitespace
6. **Storing Data**: The extracted data is saved to a CSV file

### **Why Web Scraping?**
- Collect data that's not available through APIs
- Automate repetitive data collection tasks
- Monitor website changes and updates
- Gather competitive intelligence
- Research and analysis

---

## 📁 Project Structure

```
crawler_project/
├── crawler.py           # Main entry point
├── scraper.py           # Core scraping logic
├── utils.py             # Utility functions
├── requirements.txt     # Python dependencies
├── data/
│   └── posts.csv        # Output data file
└── README.md            # This file
```

---

## 📦 Dependencies

The project requires the following Python libraries:

```
requests          - For making HTTP requests to websites
beautifulsoup4    - For parsing and navigating HTML content
pandas            - For data manipulation and CSV export
```

Install them using:
```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run the Project

### **Prerequisites:**
- Python 3.6 or higher installed
- pip (Python package manager)

### **Step-by-Step Instructions:**

1. **Navigate to the project directory:**
   ```bash
   cd crawler_project
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the crawler:**
   ```bash
   python crawler.py
   ```

4. **Output:**
   - The script will print progress messages showing which page is being scraped
   - On completion, data will be saved to `data/posts.csv`
   - A success message will be displayed: ✅ Data saved in data/posts.csv

### **Example Output:**
```
Starting crawler...
Scraping Page 1...
Scraping Page 2...
Scraping Page 3...
...
✅ Data saved in data/posts.csv
```

---

## 💻 Code Explanation

### **1. crawler.py - Main Entry Point**

```python
import pandas as pd
from scraper import scrape_forum

def main():
    base_url = "https://quotes.toscrape.com/page/"
    
    print("Starting crawler...")
    
    # Call the scraper function with base URL
    data = scrape_forum(base_url)

    # Convert data to DataFrame and save as CSV
    df = pd.DataFrame(data)
    df.to_csv("data/posts.csv", index=False)

    print("✅ Data saved in data/posts.csv")

if __name__ == "__main__":
    main()
```

**What it does:**
- Sets the base URL for the website to scrape
- Calls the `scrape_forum()` function from `scraper.py`
- Converts the returned list of dictionaries into a pandas DataFrame
- Exports the DataFrame to a CSV file
- Prints status messages

---

### **2. scraper.py - Core Scraping Logic**

```python
import requests
from bs4 import BeautifulSoup
from utils import clean_text

def scrape_forum(base_url):
    all_data = []          # List to store all extracted data
    seen = set()           # Set to track duplicate quotes
    page = 1               # Start from page 1

    while True:
        # Construct URL for current page
        url = f"{base_url}{page}/"
        print(f"Scraping Page {page}...")

        # Send HTTP GET request
        response = requests.get(url)

        # Check if request was successful (status code 200)
        if response.status_code != 200:
            break

        # Parse HTML content using BeautifulSoup
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Find all quote elements
        posts = soup.find_all("div", class_="quote")

        # If no posts found, end of pagination reached
        if not posts:
            break

        # Extract data from each quote element
        for post in posts:
            # Find text and author tags
            text_tag = post.find("span", class_="text")
            author_tag = post.find("small", class_="author")

            # Clean extracted text using utils function
            text = clean_text(text_tag)
            author = clean_text(author_tag)

            # Avoid storing duplicate quotes
            if text not in seen:
                seen.add(text)
                # Store as dictionary
                all_data.append({
                    "Text": text,
                    "Author": author,
                    "Page": page
                })

        # Move to next page
        page += 1

    return all_data
```

**Key Components:**

| Component | Purpose |
|-----------|---------|
| `all_data` | List storing all scraped quotes |
| `seen` | Set for tracking duplicates (fast lookup) |
| `while True` | Loop continues until no more pages |
| `requests.get()` | Makes HTTP request to fetch page |
| `BeautifulSoup()` | Parses HTML into navigable structure |
| `find_all()` | Locates all quote elements |
| `find()` | Locates specific text/author tags |

---

### **3. utils.py - Utility Functions**

```python
def clean_text(tag):
    """
    Extract and clean text from HTML tag
    
    Args:
        tag: BeautifulSoup tag object
    
    Returns:
        str: Cleaned text or "No Content" if tag is None
    """
    if tag:
        return tag.get_text(strip=True)
    return "No Content"
```

**What it does:**
- Takes an HTML tag as input
- Extracts text using `get_text()`
- `strip=True` removes leading/trailing whitespace
- Returns "No Content" if tag doesn't exist (error handling)

---

## 📊 Output Data Format

The script generates `data/posts.csv` with the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| Text | The quote text | "The way to get started is to quit talking..." |
| Author | Author of the quote | Steve Jobs |
| Page | Which page it was found on | 1 |

---

## ⚠️ Important Considerations

### **Before Scraping:**
- ✅ Always check the website's `robots.txt` file
- ✅ Review the website's Terms of Service
- ✅ Add delays between requests to avoid overloading servers
- ✅ Consider using the website's API if available
- ✅ Respect rate limits and crawl delays

### **Ethical Web Scraping:**
- Don't overwhelm server resources
- Identify your scraper with proper User-Agent headers
- Cache results when possible
- Update your scraper if the website structure changes
- Some websites prohibit scraping - always check first

---

## 🔧 Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Install dependencies: `pip install -r requirements.txt` |
| `Connection Error` | Check internet connection or website availability |
| `No data collected` | Website structure may have changed; inspect HTML and update selectors |
| `Slow execution` | Add delays between requests to respect server limits |

---

## 📝 Example Use Cases

1. **Price Monitoring**: Track competitor prices over time
2. **Job Listings**: Collect job postings from multiple sources
3. **News Aggregation**: Gather articles from various news sites
4. **Real Estate Data**: Extract property listings and prices
5. **Research**: Collect data for academic or market research

---

## 🎓 Learning Resources

- [BeautifulSoup Documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Requests Library Guide](https://requests.readthedocs.io/)
- [Web Scraping Ethics](https://scrapy.org/ethics/)
- [CSS Selectors Reference](https://www.w3schools.com/cssref/css_selectors.asp)

---

## 📄 License

This project is for educational purposes. Please respect website terms of service when scraping.

---

**Created for**: Internship - Week 2 Tasks  
**Last Updated**: June 2026
