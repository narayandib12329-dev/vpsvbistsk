from bs4 import BeautifulSoup
import io

with io.open('full_html.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')
    
out = io.open('parsed_links.txt', 'w', encoding='utf-8')
for a in soup.find_all('a'):
    href = a.get('href', '')
    if 'photo' in href or 'gallery' in href:
        out.write(f"LINK: {href} | TEXT: {a.get_text(strip=True)}\n")

for img in soup.find_all('img'):
    src = img.get('src', '')
    if 'photo' in src or 'gallery' in src or 'upload' in src:
        out.write(f"IMG: {src} | ALT: {img.get('alt', '')}\n")

out.close()
