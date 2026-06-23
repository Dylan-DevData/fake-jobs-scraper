import requests
from bs4 import BeautifulSoup
import csv

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

data = []
page = 1

print("Démarrage de l'extraction...")

while True:
    url = f"https://quotes.toscrape.com/page/{page}/"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Erreur statut {response.status_code} sur la page {page}. Arrêt.")
        break

    soup = BeautifulSoup(response.content, 'html.parser')
    quotes = soup.find_all('div', class_='quote')

    if not quotes:
        print(f"Aucune citation sur la page {page}. Fin du scraping.")
        break

    for quote in quotes:
        texte  = quote.find('span', class_='text').text.strip()
        auteur = quote.find('small', class_='author').text.strip()
        tags   = [tag.text.strip() for tag in quote.find_all('a', class_='tag')]
        tags_str = ', '.join(tags)

        data.append([texte, auteur, tags_str])

    print(f"  Page {page} : {len(quotes)} citations extraites.")
    page += 1

# Enregistrement CSV
with open('citations.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Citation', 'Auteur', 'Tags'])
    writer.writerows(data)

print(f"\n✅ Extraction terminée ! {len(data)} citations enregistrées dans citations.csv")