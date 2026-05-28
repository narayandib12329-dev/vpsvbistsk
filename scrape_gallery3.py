import requests
from bs4 import BeautifulSoup

url = "https://www.vbistinsukia.com/thumbnail_photo"
headers = {"User-Agent": "Mozilla/5.0"}
resp = requests.get(url, headers=headers)
soup = BeautifulSoup(resp.content, 'html.parser')

with open("full_html.html", "wb") as f:
    f.write(soup.prettify(encoding='utf-8'))
