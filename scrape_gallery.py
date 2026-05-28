import os
import django
import sys
import requests
from bs4 import BeautifulSoup

sys.path.append('C:\\Users\\DELL\\Desktop\\WEB_MASTER')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vbis_school.settings')
django.setup()

url = "https://www.vbistinsukia.com/thumbnail_photo"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

print("Fetching main gallery page...")
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, 'html.parser')

items = []
# Assuming the gallery is standard grid. Search for links that look like category links.
for a in soup.find_all('a'):
    href = a.get('href', '')
    if 'thumbnail_photo' in href or 'photo' in href:
        items.append({
            'text': a.get_text(strip=True),
            'href': href
        })
        
print(f"Items found: {len(items)}")
for i, item in enumerate(items[:20]):
    print(f"{i}: {item['text']} -> {item['href']}")
