import requests
from bs4 import BeautifulSoup

def scrape_headlines():
    # You can change this to any news site you want
    url = "https://www.bbc.com/news"

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # raise error for bad status codes
    except requests.exceptions.RequestException as e:
        print(f"Error while making GET request: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    # Collect headlines from h1, h2, h3 tags
    headlines = []
    for tag in soup.find_all(["h1", "h2", "h3"]):
        text = tag.get_text(strip=True)
        if text and text not in headlines:
            headlines.append(text)

    if not headlines:
        print("No headlines found.")
        return

    # Save to a text file
    output_file = "headlines.txt"
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            for i, title in enumerate(headlines, start=1):
                f.write(f"{i}. {title}\n")
        print(f"Saved {len(headlines)} headlines to {output_file}")
    except OSError as e:
        print(f"Error while writing to file: {e}")


if __name__ == "__main__":
    scrape_headlines()
