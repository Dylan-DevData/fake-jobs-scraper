import requests
from bs4 import BeautifulSoup
import csv

#  Récupération de la page
url = "https://realpython.github.io/fake-jobs/"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

#  Identification des conteneurs
job_cards = soup.find_all('div', class_='card-content')

#  Extraction et traitement (avec gestion des cas limites)
data = []
for card in job_cards:
    # On utilise .get_text() pour extraire le texte et .strip() pour nettoyer les espaces
    title = card.find('h2').text.strip() if card.find('h2') else "N/A"
    company = card.find('h3').text.strip() if card.find('h3') else "N/A"
    location = card.find('p', class_='location').text.strip() if card.find('p', class_='location') else "N/A"
    
    # Pour l'URL, il faut aller chercher l'attribut 'href' du lien <a>
    link_tag = card.find('a', string='Learn more')
    link = link_tag['href'] if link_tag else "N/A"
    
    data.append([title, company, location, link])

#  Enregistrement en CSV
with open('offres_emploi.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Titre', 'Entreprise', 'Lieu', 'URL']) # En-têtes
    writer.writerows(data)

print("Extraction terminée ! Le fichier offres_emploi.csv a été créé.")