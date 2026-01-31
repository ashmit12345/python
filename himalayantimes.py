import json
import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Target URL for The Himalayan Times
url = "https://thehimalayantimes.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Initialize articles_data list
articles_data = []

# 1. Get grid section articles
grid_section = soup.find('div', class_='ht-homepage-left-articles')
if grid_section:
    grid_items = grid_section.find_all('div', class_='latest_style_2_item')
    for item in grid_items[:5]:  # Get first 5 grid items
        title_elem = item.find('h3', class_='alith_post_title')
        if title_elem:
            a_tag = title_elem.find('a')
            if a_tag:
                title = a_tag.get_text(strip=True)
                url = a_tag['href']
                
                # Get description if available
                desc_elem = item.find('div', class_='alith_post_except')
                content = desc_elem.get_text(strip=True) if desc_elem else ""
                
                articles_data.append({
                    'title': title,
                    'content': content,
                    'url': url,
                    'scraped_at': datetime.now().isoformat()
                })

# 2. Get headline articles (without images)
headline_articles = soup.find_all('h3', class_='alith_post_title')
for article in headline_articles[:5]:  # Get first 5 headlines
    a_tag = article.find('a')
    if a_tag:
        title = a_tag.get_text(strip=True)
        url = a_tag['href']
        
        # Check if this article is already added from grid section
        already_exists = False
        for existing_article in articles_data:
            if existing_article['url'] == url:
                already_exists = True
                break
        
        # Only add if not already in the list
        if not already_exists:
            articles_data.append({
                'title': title,
                'content': "",
                'url': url,
                'scraped_at': datetime.now().isoformat()
            })

print(f"Found {len(articles_data)} articles")
print(articles_data)

filename = "himalayan_times.txt"
with open(filename, "a") as f:  
    json.dump(articles_data, f, indent=4)