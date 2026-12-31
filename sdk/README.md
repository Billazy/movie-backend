# MovieLens SDK

Un SDK Python simple et intuitif pour interagir avec l'API REST **MovieLens**.

Conçu pour les **Data Analysts**, **Data Scientists** et développeurs Python, il facilite l'accès aux données MovieLens et leur exploitation directement depuis vos applications Python et notebooks Jupyter.

Le SDK s'appuie sur **Pydantic** pour la validation et la structuration des données, et propose une intégration avec **Pandas** pour faciliter l'analyse et la manipulation des données.

[![PyPI version](https://img.shields.io/badge/pypi%20package-0.0.6-brightgreen.svg)](https://pypi.org/project/billazy-movielens-client/) [![Python](https://img.shields.io/pypi/pyversions/billazy-movielens-client.svg)](https://pypi.org/project/billazy-movielens-client/) [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

---

## Installation

Installez le SDK directement depuis PyPI :

```bash
pip install billazy-movielens-client
```

Pour installer une version précise :

```bash
pip install billazy-movielens-client==0.0.5
```

**Dépendances principales :**

- HTTPX : communication avec l'API REST.
- Pydantic : validation et structuration des données.
- Pandas : manipulation et analyse des données sous forme de DataFrames.
- Python-dotenv : chargement des variables d'environnement.

---

## Configuration

Importez les deux classes principales et configurez l'URL de votre API.

```python
from movies_sdk import MovieClient, MovieConfig

# Configuration avec l'API hébergée sur Render
config = MovieConfig(
    movie_base_url="https://movie-backend-mvwv.onrender.com"
)

# Initialisation du client
client = MovieClient(config=config)
```

Vous pouvez également utiliser une API exécutée localement :

```python
config = MovieConfig(
    movie_base_url="http://localhost:8080"
)

client = MovieClient(config=config)
```

---

## Tester le SDK

### 1. Vérifier que l'API est opérationnelle

```python
print("Health check:")
print(client.health_check())
```

Cette méthode permet de vérifier que le SDK communique correctement avec l'API.

### 2. Récupérer un film par son identifiant

```python
movie = client.get_movie(1)

print(movie)
print(movie.title)
print(type(movie))
```

Cette méthode récupère les informations détaillées d'un film à partir de son identifiant.

### 3. Lister les films

```python
movies = client.list_movies(limit=5)

for movie in movies:
    print(movie)
```

Vous pouvez limiter le nombre de films récupérés grâce au paramètre `limit`.

### 4. Récupérer une note spécifique

```python
rating = client.get_rating(
    user_id=1,
    movie_id=1
)

print(rating)
```

Cette méthode récupère la note attribuée à un film par un utilisateur donné.

### 5. Récupérer les liens d'un film

```python
link = client.get_link(movie_id=1)

print(link)
```

Cette méthode permet notamment de récupérer les identifiants externes associés au film.

### 6. Consulter les statistiques de l'API

```python
analytics = client.get_analytics()

print(analytics)
```

Cette méthode permet de consulter les statistiques globales de la base de données MovieLens.

---

## Modes de sortie disponibles

Le SDK est conçu pour faciliter l'exploitation des données selon vos besoins.

Les méthodes de récupération de listes peuvent proposer plusieurs formats de sortie :

| Format     | Description                           |
| ---------- | ------------------------------------- |
| `pydantic` | Objets Pydantic structurés et validés |
| `dict`     | Dictionnaires Python                  |
| `pandas`   | DataFrames Pandas                     |

### Exemple : objets Pydantic

```python
movies = client.list_movies(limit=5)

print(movies)
print(type(movies))
```

### Exemple : dictionnaires Python

```python
movies_dict = client.list_movies(
    limit=10,
    output_format="dict"
)

print(movies_dict)
```

### Exemple : DataFrame Pandas

```python
movies_df = client.list_movies(
    limit=5,
    output_format="pandas"
)

print(movies_df)
print(type(movies_df))
```

Les DataFrames permettent ensuite d'utiliser les fonctionnalités de Pandas pour filtrer, trier, agréger et analyser les données.

---

## Exemple d'utilisation avec Jupyter Notebook

Le SDK peut être utilisé directement dans un notebook Jupyter.

```python
from movies_sdk import MovieClient, MovieConfig

config = MovieConfig(
    movie_base_url="https://movie-backend-mvwv.onrender.com"
)

client = MovieClient(config=config)

# Vérifier la connexion
print(client.health_check())

# Récupérer les cinq premiers films
movies_df = client.list_movies(
    limit=5,
    output_format="pandas"
)

# Afficher les données
display(movies_df)
```

---

## API MovieLens

Le SDK communique avec une API REST construite avec FastAPI et utilisant une base de données SQLite.

Les principales ressources disponibles sont :

- Films (`movies`)
- Notes (`ratings`)
- Tags (`tags`)
- Liens externes (`links`)
- Statistiques (`analytics`)

La base de données utilisée est issue du jeu de données MovieLens Small.

---

## Public cible

Ce SDK s'adresse notamment aux :

- **Data Analysts** : exploration, filtrage et analyse des données.
- **Data Scientists** : préparation des données pour les analyses et modèles.
- **Développeurs Python** : intégration des données MovieLens dans des applications.
- **Étudiants et passionnés de Data** : apprentissage de Python, des API REST et de l'analyse de données.

---

## Licence

Ce projet est distribué sous licence **MIT**.

---

## Liens utiles

- **API Render :** https://movie-backend-mvwv.onrender.com
- **Documentation interactive de l'API :** https://movie-backend-mvwv.onrender.com/docs
- **Package PyPI :** https://pypi.org/project/billazy-movielens-client/
- **Version 0.0.6 :** https://pypi.org/project/billazy-movielens-client/0.0.6/
