import feedparser
import time
import os

RSS_URL = "https://feeds.bbci.co.uk/news/rss.xml"


def fetch_headlines():
    feed = feedparser.parse(RSS_URL)
    entries = feed.entries[:20]

    if not entries:
        raise RuntimeError("No headlines found in RSS feed.")

    with open("headlines.txt", "w", encoding="utf-8") as file:
        for i, entry in enumerate(entries, start=1):
            title = entry.title.strip()
            print(f"{i}. {title}")
            file.write(f"{i}. {title}\n")


if __name__ == "__main__":
    while True:
        os.system("cls")  # Windows (use "clear" on Linux/Mac)

        print("=" * 60)
        print("BBC NEWS - LATEST HEADLINES")
        print("=" * 60)

        try:
            fetch_headlines()
            print("\nRefreshing in 30 seconds... (Press Ctrl+C to stop)")

        except Exception as e:
            print("Error:", e)

        time.sleep(30)