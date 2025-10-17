import requests
from bs4 import BeautifulSoup

def fetch_news(max_total=3):
    # لینک RSS برای اخبار هوش مصنوعی و تکنولوژی
    url = 'https://news.google.com/rss/search?q=artificial+intelligence+OR+technology&hl=en-US&gl=US&ceid=US:en'
    response = requests.get(url)
    soup = BeautifulSoup(response.content, features='xml')
    items = soup.findAll('item')[:max_total]

    news_list = []
    for item in items:
        news_list.append({
            'title': item.title.text,
            'link': item.link.text
        })
    return news_list

# تست ساده
if __name__ == "__main__":
    news = fetch_news()
    for n in news:
        print(n['title'], n['link'])
