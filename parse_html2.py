from bs4 import BeautifulSoup
import io

with io.open('full_html.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')
    
out = io.open('gallery_categories.txt', 'w', encoding='utf-8')
# Find all images that contain THUMBNAILS
for img in soup.find_all('img'):
    src = img.get('src', '')
    if 'THUMBNAILS' in src:
        # Find exactly where this image is placed. It's likely wrapped in an anchor tag and a title div.
        parent = img.find_parent('a')
        if parent:
            text = parent.get_text(strip=True)
            href = parent.get('href')
            out.write(f"CAT_LINK: {href} | TEXT: {text} | IMG: {src}\n")
out.close()
