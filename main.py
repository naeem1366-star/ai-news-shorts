from fetch_news import fetch_news
from make_video import make_video

if __name__ == "__main__":
    news_list = fetch_news(max_total=1)  # فقط یک خبر مهم
    for news in news_list:
        title = news['title']
        filename = "short.mp4"
        make_video(title, filename)
        print(f"Video created: {filename}")
