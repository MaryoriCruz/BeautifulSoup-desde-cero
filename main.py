import requests
from bs4 import BeautifulSoup
from collections import Counter

# 1. URL de la web
url = "https://quotes.toscrape.com"
response = requests.get(url)

# 2. Crear el objeto BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# 3. Buscar todas las citas
quotes = soup.find_all("div", class_="quote")

# 4. Extraer autores
authors = []

for quote in quotes:
    author = quote.find("small", class_="author").get_text()
    authors.append(author)

# 5. Contar citas por autor
author_count = Counter(authors)

# 6. Guardar los datos en un archivo
with open("autores.txt", "w", encoding="utf-8") as file:
    file.write("Número de citas por autor\n")
    file.write("--------------------------\n")

    for author, count in author_count.items():
        file.write(f"{author}: {count} cita(s)\n")

print("✅ Datos guardados correctamente en autores.txt")
