
import requests
import bs4


KEYWORDS = ['дизайн', 'фото', 'web', 'Python']
webpage = 'https://habr.com'
articles_webpage = 'https://habr.com/ru/articles/'
response = requests.get(articles_webpage)

soup = bs4.BeautifulSoup(response.text, features='lxml')

articles_list = soup.select_one('div.tm-articles-list')
articles = articles_list.select('article.tm-articles-list__item')

def key_word_searcher(text):
    for paragraphs in text:
        for keyword in KEYWORDS:
            if keyword in paragraphs.text.strip():
                return keyword
    return None


for article in articles:
    article_title = article.select_one('a.tm-title__link')
    if article_title:
        title = article_title.text.strip()
        article_page = webpage+article.select_one('a.tm-title__link')['href']

        response = requests.get(article_page)
        soup = bs4.BeautifulSoup(response.text, features='lxml')

        full_article = soup.select_one('div.article-body')
        time = soup.select_one('time')['datetime']
        full_article_body = full_article.select_one('div.article-formatted-body')
        full_article_body_text = full_article_body.select('p')

        a = key_word_searcher(full_article_body_text)
        if a:
            print(f'<{time}> - <{title}> - <{article_page}>')