import os
import django
import sys

sys.path.append('C:\\Users\\DELL\\Desktop\\WEB_MASTER')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vbis_school.settings')
django.setup()

from core.models import GalleryCategory, Gallery

# The categories found in the HTML side menu
categories_raw = "SPORTS DAY CELEBRATION 2025 | BIRTHDAY CELEBRATION OF DR. BHUPEN HAZARIKA | KRISHNA JANMASHTAMI | GANESH CHATURTHI CELEBRATION 2025 | CBSE TRAINING- CBP-2005,SCHOOL HEALTH WELLNESS | WORD ENVIRONMENT DAY CELEBRATION | KARATE BELT DISTRIBUTION CEREMONY | SATI SADHANI DIVAS"
cat_names = [c.strip().title() for c in categories_raw.split('|') if c.strip()]

# Create categories if they don't exist
created_cats = []
for name in cat_names:
    cat, created = GalleryCategory.objects.get_or_create(name=name)
    created_cats.append(cat)

# The thumbnails found on the site
image_urls = [
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1768985409_22efe32d3d02a7057e69.jpeg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1757304840_60d17449b3d43c67d4a2.jpeg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1756285422_697729bf0b170884191a.jpeg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1756285014_ecfd16cef5d31831dbc0.jpeg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1755064982_8c09a2ef36fe420a39ef.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1749627966_72caeb1af3dd122a9e20.png",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1748078420_2db2cd8049b7f680f5df.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1745388369_95fb8572a4a7983a6163.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1745387621_b634917a4721c5fa6a06.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1742958893_4514b36322ade7d11cc0.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1739000580_33c015ccfafe02251c45.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1738991196_ad637158011d5aa82277.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1738054397_306c9403986951f3417c.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1738041674_53eac6db6dc1dbaab8d4.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1737698664_3a534b91ffae536c4ed6.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1737086120_1dd03b042a9eb54abf3c.jpeg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1735884813_c991dde9248d62031739.jpg",
    "https://www.vbistinsukia.com/public/uploads/THUMBNAILS/1732250618_f9a8d6dcd0c81d24dada.jpg"
]

# Wipe old URL images and re-import
Gallery.objects.filter(image_url__isnull=False).delete()

# Create Gallery records, assigning them evenly to categories and generating a title
cat_len = len(created_cats)
for i, url in enumerate(image_urls):
    cat = created_cats[i % cat_len]
    Gallery.objects.create(
        title=f"{cat.name} Image {i//cat_len + 1}",
        image_url=url,
        category=cat
    )
print(f"Successfully populated {len(image_urls)} images into {len(created_cats)} categories!")
