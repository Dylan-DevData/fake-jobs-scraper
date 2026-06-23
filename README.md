# Extracteur de Citations Web (Quotes Scraper)

Ce projet est un scraper web développé en Python qui extrait des citations depuis le site [Quotes to Scrape](https://quotes.toscrape.com).

## Fonctionnalités

- Extraction automatique de toutes les pages (pagination complète)
- Récupération de la citation, de l'auteur et des tags associés
- Gestion des cas limites (champs manquants)
- Exportation des données dans un fichier `citations.csv`

## Technologies utilisées

- Python 3
- `requests` — pour récupérer les pages web
- `beautifulsoup4` — pour analyser le HTML
- `csv` — pour sauvegarder les données

## Instructions d'exécution

1. Clonez ce dépôt :
   ```
   git clone https://github.com/Dylan-DevData/fake-jobs-scraper.git
   ```

2. Installez les dépendances :
   ```
   pip install -r requirements.txt
   ```

3. Lancez le script :
   ```
   python main.py
   ```

4. Le fichier `citations.csv` sera créé dans le même dossier.

## Exemple de résultat

| Citation | Auteur | Tags |
|---|---|---|
| "The world as we have created it..." | Albert Einstein | change, deep-thoughts |
| "It is our choices..." | J.K. Rowling | abilities, choices |

## Lien du projet

[https://quotes.toscrape.com](https://quotes.toscrape.com)