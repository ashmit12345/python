import json
import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Target URL
url = 'https://english.dcnepal.com/'

# Fetch the page
response = requests.get(url)
soup = BeautifulSoup(response.text, features='html.parser')

# Find trending news
trending_news = soup.find_all('div', class_='thumbnail-news')
articles_url = []

for each_update in trending_news:
    content = each_update.find('h3')
    if content:
        link = content.find('a')
        if link and link.get('href'):
            url = link['href']
            articles_url.append(url)

print(f"Found {len(articles_url)} article URLs")

# Visit articles and extract content
articles_data = []
for each_article_url in articles_url:
    try:
        article_response = requests.get(each_article_url)
        article_soup = BeautifulSoup(article_response.text, features='html.parser')
        
        # Extract title
        title_section = article_soup.find('section', class_='single__content uk-margin-medium-top')
        if title_section:
            title = title_section.find('h1').get_text(strip=True)
        else:
            # Fallback if the class changes
            title_elem = article_soup.find('h1')
            title = title_elem.get_text(strip=True) if title_elem else "No title found"
        
        # Extract content
        content_div = article_soup.find('div', class_='news__wrap uk-margin-small-top')
        if content_div:
            content_paragraphs = content_div.find_all('p')
            content = '\n'.join(p.get_text(strip=True) for p in content_paragraphs)
        else:
            # Fallback for content
            content = ""
        
        articles_data.append({
            'title': title,
            'content': content,
            'url': each_article_url,
            'scraped_at': datetime.now().isoformat()
        })
        
    except Exception as e:
        print(f"Error processing {each_article_url}: {e}")
        # Add the article URL anyway with error message
        articles_data.append({
            'title': "Error fetching article",
            'content': f"Error: {str(e)}",
            'url': each_article_url,
            'scraped_at': datetime.now().isoformat()
        })

print(f"Successfully scraped {len(articles_data)} articles")


filename = "dcn.txt"
with open(filename, "a") as f:
    json.dump(articles_data, f, indent=4)

print(f"Data saved to {filename}")