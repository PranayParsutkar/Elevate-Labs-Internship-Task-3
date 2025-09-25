import requests
from bs4 import BeautifulSoup

def scrape_toi_headlines():
    url = "https://timesofindia.indiatimes.com/home/headlines"
    headers = {
        "User-Agent": ("Chrome/122.0.0.0 Safari/537.36")
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("Error fetching the page:", e)
        return

    soup = BeautifulSoup(response.text, "html.parser")
    headlines = soup.select("span.w_tle > a")
    if not headlines:
        print("No headlines found. Website structure may have changed.")
        return
    with open("headlines.txt", "w", encoding="utf-8") as f:
        for idx, h in enumerate(headlines[:20], 1):
            text = h.get_text(strip=True)
            if text:
                f.write(f"{idx}. {text}\n")
    print("Headlines saved to headlines.txt")

if __name__ == "__main__":
    scrape_toi_headlines()
