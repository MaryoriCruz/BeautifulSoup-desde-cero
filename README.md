# 📘 BeautifulSoup desde cero (Guía paso a paso)

Este repositorio está pensado como **material de apoyo para clase**. La idea es que cualquier persona, incluso empezando desde cero, pueda **seguir los pasos uno a uno**, entender qué hace BeautifulSoup y reproducir el ejercicio sin perderse.

Aquí no solo hay código: hay **explicaciones**, contexto y razones de por qué hacemos cada cosa.

---

## 🧠 ¿Qué es BeautifulSoup?

BeautifulSoup es una **biblioteca de Python** que se utiliza para **extraer información de páginas web** escritas en HTML o XML.

Cuando visitamos una web desde el navegador, lo que realmente existe por debajo es un documento HTML lleno de etiquetas (`<div>`, `<p>`, `<a>`, etc.). BeautifulSoup nos permite **leer ese documento como si fuera un árbol**, movernos por él y sacar exactamente la información que nos interesa.

Dicho de forma simple:

> BeautifulSoup convierte una página web caótica en algo que Python puede entender y manipular fácilmente.

No descarga la web por sí sola, ni ejecuta JavaScript. Su trabajo es **interpretar** el contenido HTML una vez que ya lo tenemos.

---

## 🌐 ¿Qué es el Web Scraping?

El **web scraping** es la técnica de extraer datos de páginas web de forma automática.

En lugar de copiar y pegar información manualmente (lo que puede llevar horas), escribimos un programa que:

1. Accede a una web
2. Lee su contenido HTML
3. Extrae solo los datos que necesitamos
4. Los guarda o procesa

BeautifulSoup es una de las herramientas más usadas para web scraping en Python porque es **simple, legible y muy flexible**.

---

## 🎯 Objetivo del ejercicio

En este ejercicio vamos a:

* Acceder a una web real
* Analizar su HTML
* Extraer autores de citas
* Contar cuántas citas tiene cada autor
* Guardar el resultado en un archivo `.txt`

Web utilizada:
👉 [https://quotes.toscrape.com](https://quotes.toscrape.com)

Esta web está pensada específicamente para practicar scraping.

---

## 📁 Paso 1: Crear la carpeta del proyecto

Primero abrimos la terminal y nos colocamos en la ruta donde queremos trabajar.

Luego creamos la carpeta del proyecto:

```bash
mkdir beautifulsoup
```

Entramos en ella:

```bash
cd beautifulsoup
```

Aquí vivirá todo nuestro proyecto.

---

## 🐍 Paso 2: Crear y activar el entorno virtual

Un **entorno virtual** sirve para aislar las librerías de un proyecto y no mezclarlas con otros.

Creamos el entorno virtual:

```bash
python -m venv venv
```

Activamos el entorno:

### En Windows (Git Bash / PowerShell):

```bash
source venv/Scripts/activate
```

### En macOS / Linux:

```bash
source venv/bin/activate
```

Si todo va bien, veremos algo como:

```
(venv)
```

Eso significa que el entorno está activo y que todo lo que instalemos a partir de ahora quedará aislado en este proyecto.

---

## 📦 Paso 3: Instalar las dependencias

Ahora instalamos las librerías necesarias.

### Requests (para descargar la web)

```bash
pip install requests
```

### BeautifulSoup

```bash
pip install beautifulsoup4
```

Estas librerías se instalarán **solo dentro del entorno virtual**.

---

## 📂 Estructura del proyecto

Al finalizar el ejercicio, la estructura del proyecto se verá aproximadamente así:

```
beautifulsoup/
│
├── venv/            # Entorno virtual (no se sube a GitHub)
├── main.py          # Archivo principal con el código
├── autores.txt      # Archivo generado con los resultados
└── README.md        # Guía paso a paso del proyecto
```

Esta estructura ayuda a mantener el proyecto ordenado y facilita que otras personas lo entiendan.

---

## 📝 Paso 4: Crear el archivo principal

Creamos el archivo donde estará nuestro código:

```bash
touch main.py
```

Abrimos `main.py` en nuestro editor de código.

---

## 🧪 Paso 5: Código del ejercicio (explicado paso a paso)

### Importaciones

```python
import requests
from bs4 import BeautifulSoup
from collections import Counter
```

* `requests`: descarga el HTML de la web
* `BeautifulSoup`: analiza el HTML
* `Counter`: cuenta elementos repetidos (muy útil)

---

### Descargar la web

```python
url = "https://quotes.toscrape.com"
response = requests.get(url)
```

Aquí hacemos una petición HTTP y obtenemos el HTML de la página.

---

### Crear el objeto BeautifulSoup

```python
soup = BeautifulSoup(response.text, "html.parser")
```

BeautifulSoup transforma el HTML en un **árbol navegable**, donde cada etiqueta es un nodo.

---

### Buscar las citas

```python
quotes = soup.find_all("div", class_="quote")
```

Buscamos todos los `div` que tienen la clase `quote`. Cada uno representa una cita.

---

### Extraer autores

```python
authors = []

for quote in quotes:
    author = quote.find("small", class_="author").get_text()
    authors.append(author)
```

* Recorremos cada cita
* Buscamos el autor dentro de ella
* Guardamos el nombre en una lista

---

### Contar cuántas citas tiene cada autor

```python
author_count = Counter(authors)
```

Esto crea un diccionario automático como:

```
{'Albert Einstein': 3, 'Jane Austen': 1}
```

---

### Guardar los datos en un archivo

```python
with open("autores.txt", "w", encoding="utf-8") as file:
    file.write("Número de citas por autor\n")
    file.write("--------------------------\n")

    for author, count in author_count.items():
        file.write(f"{author}: {count} cita(s)\n")
```

* Se crea el archivo `autores.txt`
* Se escriben los resultados línea por línea
* `utf-8` evita problemas con tildes y caracteres especiales

---

### Mensaje final

```python
print("Datos guardados correctamente en autores.txt")
```

Esto confirma que todo el proceso terminó bien.

---

## ▶️ Paso 6: Ejecutar el programa

Desde la terminal:

```bash
python main.py
```

Al finalizar, aparecerá el archivo `autores.txt` con los resultados.

---

## 📚 Diccionario técnico (para no perderse)

Este apartado está pensado para aclarar palabras técnicas que aparecen durante el ejercicio y que pueden generar confusión cuando se está empezando.

### 🔍 Web Scraping

El **web scraping** es la técnica que permite extraer información de páginas web de forma automática mediante código. En lugar de copiar y pegar datos manualmente, se escribe un programa que accede a una web, analiza su contenido y obtiene solo la información que nos interesa.

### 🌳 Árbol (o árbol del HTML)

Cuando BeautifulSoup analiza una página web, convierte el HTML en una estructura llamada **árbol**. Esto significa que las etiquetas HTML se organizan como si fueran ramas:

* El documento completo es el tronco
* Las etiquetas principales son ramas grandes
* Las etiquetas internas son ramas más pequeñas

Gracias a esta estructura, podemos navegar por la web como si estuviéramos recorriendo un árbol y decir cosas como: “entra en este `div`, luego busca este `span` y saca su texto”.

### 🧩 Etiqueta (tag)

Una **etiqueta HTML** es un elemento del lenguaje HTML, por ejemplo: `<div>`, `<p>`, `<a>`, `<span>`. BeautifulSoup trabaja directamente con estas etiquetas para encontrar información.

### 🪜 Clase (class)

La **clase** es un atributo del HTML que sirve para identificar elementos. Por ejemplo:

```html
<div class="quote"></div>
```

En BeautifulSoup usamos las clases para localizar elementos concretos dentro del HTML.

### ✂️ Parsear / Análisis sintáctico

**Parsear** significa analizar un texto (en este caso HTML) para entender su estructura. BeautifulSoup actúa como un traductor que toma el HTML crudo y lo convierte en algo que Python puede entender y recorrer.

### 📄 HTML

HTML es el lenguaje con el que están hechas las páginas web. Define la estructura del contenido (títulos, párrafos, enlaces, etc.), pero no ejecuta lógica ni programación.

### 📦 Librería

Una **librería** es un conjunto de herramientas ya creadas por otros programadores que podemos reutilizar. BeautifulSoup es una librería que nos ahorra muchísimo trabajo.

---

## 📌 Conclusión

Este ejercicio muestra el flujo completo de un proyecto de web scraping:

* Preparar entorno
* Descargar una web
* Analizar su estructura
* Extraer información útil
* Guardar resultados

Este repositorio puede usarse como **guía paso a paso** si alguien se pierde durante la clase.

---

## 💛 Mensaje final

Si has llegado hasta aquí, **lo hiciste increíble**.

No solo ejecutaste código: entendiste qué es BeautifulSoup, qué es el web scraping, cómo se organiza un proyecto en Python y cómo transformar datos de una web en información útil.

Si en algún momento te sentiste perdido o pensaste “esto es demasiado”, recuerda esto:

> Aprender programación no es cuestión de ser rápido, sino de no rendirse.

Sigue explorando, probando y equivocándote. Así es como se aprende de verdad.

✨ Gracias por llegar hasta el final. Eres genial y vas por muy buen camino 🚀
