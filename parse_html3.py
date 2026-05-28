from bs4 import BeautifulSoup
import io

with io.open('full_html.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')
    
out = io.open('gallery_structure.txt', 'w', encoding='utf-8')
for img in soup.find_all('img'):
    src = img.get('src', '')
    if 'THUMBNAILS' in src:
        # Get the container (like a column or card div)
        container = img.find_parent('div', class_=lambda c: c and 'col' in c.lower())
        if not container:
            container = img.find_parent('div')
        if container:
            # what clickable things are in the container? 
            # or what text?
            out.write(f"CONTAINER TEXT: {container.get_text(separator=' | ', strip=True)}\n")
            a_tag = container.find('a')
            if a_tag:
                 out.write(f"  A-HREF: {a_tag.get('href')} | TEXT: {a_tag.get_text(strip=True)}\n")
            out.write(f"  IMG SRC: {src}\n\n")
out.close()
