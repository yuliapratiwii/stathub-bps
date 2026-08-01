import requests
from bs4 import BeautifulSoup

URL = "https://www.antaranews.com/ekonomi"


def scrape_news():
    response = requests.get(URL)

    if response.status_code != 200:
        print("Gagal mengambil halaman")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    # Cari semua berita pada bagian "Terkini"
    articles = soup.select("div.card__post.card__post-list")

    print(f"Jumlah artikel ditemukan: {len(articles)}")

    news_list = []

    for article in articles:

        title_tag = article.find("h2")

        if title_tag is None:
            continue

        a_tag = title_tag.find("a")

        if a_tag is None:
            continue

        title = a_tag.get_text(strip=True)
        url = a_tag.get("href")

        time_tag = article.find("span", class_="text-secondary")
        publish_time = (
            time_tag.get_text(strip=True)
            if time_tag
            else "-"
        )

        news_list.append({
            "title": title,
            "url": url,
            "time": publish_time
        })

    return news_list


if __name__ == "__main__":

    news = scrape_news()

    print(f"\nTotal berita berhasil diambil: {len(news)}\n")

    for i, item in enumerate(news, start=1):
        print(f"{i}. {item['title']}")
        print(f"Waktu : {item['time']}")
        print(f"URL   : {item['url']}")
        print("-" * 60)