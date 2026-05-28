import requests
from bs4 import BeautifulSoup
import io

url = "https://www.vbistinsukia.com/thumbnail_photo"
headers = {"User-Agent": "Mozilla/5.0"}
resp = requests.get(url, headers=headers)
soup = BeautifulSoup(resp.content, 'html.parser')

with io.open("gallery_imgs.txt", "w", encoding="utf-8") as f:
    for img in soup.find_all('img'):
        src = img.get('src')
        alt = img.get('alt', '')
        # Check if it's likely a gallery image
        if src and ('gallery' in src or 'upload' in src or 'photo' in src):
            f.write(f"IMAGE: {src} | ALT: {alt}\n")
    
    # Also find any link that might link to full galleries
    for a in soup.find_all('a'):
        href = a.get('href', '')
        if 'gallery' in href or 'photo' in href:
            f.write(f"LINK: {href} | TEXT: {a.get_text(strip=True)}\n")
