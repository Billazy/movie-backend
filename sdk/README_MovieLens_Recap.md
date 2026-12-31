# MovieLens API & Python SDK --- Récapitulatif du projet

Ce document récapitule les étapes réalisées autour du projet **MovieLens
API**, de sa base SQLite et de la création puis de la publication de son
SDK Python sur PyPI.

## 1. Présentation du projet

Le projet expose une API construite avec **FastAPI**, adossée à une base
de données **SQLite** inspirée du jeu de données MovieLens Small.

L'API est hébergée sur Render :

- **URL de base :** https://movie-backend-mvwv.onrender.com

Le SDK Python permet de communiquer avec cette API sans devoir
construire manuellement les requêtes HTTP ni traiter soi-même les
réponses.

## 2. Environnement de développement

Environnement utilisé pendant les étapes décrites :

- Système : Windows
- Terminal : PowerShell
- Python : 3.15.2
- Environnement virtuel : `.venv`
- Base de données : SQLite (`movies.db`)
- API : FastAPI
- SDK : Python, avec `httpx` et `pydantic`
- Hébergement de l'API : Render
- Distribution du SDK : PyPI

Arborescence de travail :

```text
D:\CineData-End-to-End\movie-backend\
├── .venv\
├── api\
│   └── movies.db
└── sdk\
    ├── src\
    │   └── movies_sdk\
    │       ├── __init__.py
    │       ├── movie_client.py
    │       ├── movie_config.py
    │       └── schemas\
    │           ├── __init__.py
    │           └── schemas.py
    ├── README.md
    ├── pyproject.toml
    ├── test_sdk.py
    └── dist\
```

## 3. Base SQLite et API

La base `movies.db` est présente dans le dossier `api`.

Les ressources principales exposées par l'API sont :

  Ressource        Routes principales

---

  Films            `/movies` et `/movies/{movie_id}`
  Notes            `/ratings` et `/ratings/{user_id}/{movie_id}`
  Tags             `/tags` et `/tags/{user_id}/{movie_id}/{tag_text}`
  Liens            `/links` et `/links/{movie_id}`
  Statistiques     `/analytics`
  Santé de l'API   `/`

Les statistiques vérifiées sur le jeu de données sont :

  Élément      Nombre

---

  Films         9 742
  Notes       100 836
  Tags          3 683
  Liens         9 742

La route `/analytics` renvoie notamment ces quatre compteurs.

## 4. Création du SDK Python

Le SDK a été organisé dans le package Python `movies_sdk`.

Ses principaux éléments sont :

- `MovieConfig` : configuration du client, notamment l'URL de base de
  l'API.
- `MovieClient` : méthodes permettant d'appeler les routes de l'API.
- `schemas` : modèles Pydantic utilisés pour structurer et valider les
  réponses.

Exemple d'initialisation :

```python
from movies_sdk import MovieClient, MovieConfig

config = MovieConfig(
    movie_base_url="https://movie-backend-mvwv.onrender.com"
)

client = MovieClient(config=config)
```

### Méthodes testées

Les opérations suivantes ont été testées avec succès au cours du
développement :

  Méthode                               Rôle

---

  `health_check()`                      Vérifier l'état de l'API
  `get_movie(1)`                        Récupérer un film par son identifiant
  `list_movies(limit=5)`                Lister des films
  `get_rating(user_id=1, movie_id=1)`   Récupérer une note
  `get_link(movie_id=1)`                Récupérer les liens d'un film
  `get_analytics()`                     Récupérer les statistiques

Le film d'identifiant `1` est **Toy Story (1995)**.

Les réponses du SDK utilisent notamment des modèles tels que
`MovieDetailed`, `MovieSimple`, `RatingSimple`, `LinkSimple` et
`AnalyticsResponse`.

### Remarque sur les délais de réponse

Des tests antérieurs ont rencontré des délais d'attente sur certains
appels à l'API hébergée, alors que d'autres routes répondaient
correctement en HTTP 200. Un démarrage à froid de l'instance Render ou
une route momentanément lente pouvait être une piste, mais cette
hypothèse n'a pas été confirmée comme cause définitive.

## 5. Configuration de `pyproject.toml`

Le fichier `pyproject.toml` décrit les métadonnées du package, ses
dépendances et la configuration de construction.

| La configuration finale utilisée pour la publication comprend notamment |
| :----------------------------------------------------------------------: |

```toml
[build-system]
requires = ["setuptools>=69", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "billazy-movielens-client"
version = "0.0.1"
description = "Python SDK for the MovieLens API"
readme = "README.md"
requires-python = ">=3.10"

authors = [
    { name = "Billazy" }
]

classifiers = [
    "Development Status :: 3 - Alpha",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3 :: Only",
    "Operating System :: OS Independent",
]

dependencies = [
    "httpx>=0.28.1",
    "pydantic>=2.11.2",
]

[project.optional-dependencies]
pandas = [
    "pandas>=2.2"
]

[tool.setuptools.packages.find]
where = ["src"]
```

Les dépendances optionnelles permettent de proposer l'installation de
Pandas uniquement aux utilisateurs qui en ont besoin :

```powershell
pip install "billazy-movielens-client[pandas]"
```

Cette option suppose que la prise en charge de `output_format="pandas"`
est bien implémentée dans `MovieClient.list_movies`. Pendant le
développement, l'appel avec `output_format="pandas"` avait initialement
échoué car ce paramètre n'était pas encore accepté par la méthode.

**À vérifier avant de présenter cette fonctionnalité comme disponible
:** confirmer que la version publiée 0.0.1 contient effectivement cette
implémentation et que Pandas est bien déclaré comme dépendance
optionnelle.

## 6. Construction et vérification des distributions

Les outils de construction et de validation utilisés sont `build` et
`twine`.

Installation ou mise à jour :

```powershell
py -m pip install --upgrade build twine
```

Nettoyage des anciennes distributions et des fichiers de construction :

```powershell
Remove-Item -Recurse -Force .\dist, .\build -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force .\src\*.egg-info -ErrorAction SilentlyContinue
```

Construction :

```powershell
py -m build
```

Vérification des fichiers produits :

```powershell
py -m twine check dist/*
```

La validation a réussi pour les deux distributions de la version 0.0.1 :

- `billazy_movielens_client-0.0.1-py3-none-any.whl`
- `billazy_movielens_client-0.0.1.tar.gz`

Le contenu du wheel a bien inclus le module `movies_sdk` et ses fichiers
Python.

## 7. Publication sur PyPI

### 7.1 Configuration du token

La publication a été effectuée avec un token API PyPI dont la portée
était **Entire account**.

Le fichier de configuration utilisé sous Windows est :

```text
%USERPROFILE%\.pypirc
```

Sa structure est :

```ini
[distutils]
index-servers =
    pypi

[pypi]
repository = https://upload.pypi.org/legacy/
username = __token__
password = pypi-VOTRE_TOKEN_SECRET
```

Remplacer `pypi-VOTRE_TOKEN_SECRET` par le token réel uniquement dans le
fichier local.

**Sécurité :** - Ne jamais publier le token dans un dépôt Git. - Ne
jamais le placer dans le README. - Ne jamais le transmettre dans une
conversation ou une capture d'écran. - En cas d'exposition, révoquer le
token dans PyPI et en créer un nouveau. - Le fichier `.pypirc` doit
rester privé sur le poste de développement.

### 7.2 Permissions du fichier

Les permissions du fichier `.pypirc` ont été restreintes avec :

```powershell
icacls "$env:USERPROFILE\.pypirc" /inheritance:r
icacls "$env:USERPROFILE\.pypirc" /grant:r "$($env:USERNAME):(R,W)"
```

L'existence du fichier a été vérifiée :

```powershell
Test-Path "$env:USERPROFILE\.pypirc"
```

Résultat obtenu : `True`.

### 7.3 Difficultés rencontrées

Plusieurs réponses d'erreur ont été rencontrées pendant la publication :

1. **403 Forbidden** : le token ou la configuration d'authentification
   était d'abord suspecté. La configuration `.pypirc` a ensuite été
   vérifiée et corrigée.
2. **404 Not Found** : une vérification de l'adresse du dépôt PyPI a
   été nécessaire.
3. **400 Bad Request --- nom trop similaire** : PyPI a refusé les noms
   `movies-sdk`, puis `movielens-api-sdk`, car ils étaient trop
   similaires à des projets existants.
4. **Erreur TOML** : une ligne contenait un guillemet en trop :

   ```toml
   name = "billazy-movielens-client""
   ```

   La ligne a été corrigée en :

   ```toml
   name = "billazy-movielens-client"
   ```

La publication a finalement réussi avec le nom
`billazy-movielens-client`.

### 7.4 Commande de publication finale

Depuis le dossier `sdk` :

```powershell
py -m twine upload --verbose --config-file "$env:USERPROFILE\.pypirc" dist/*
```

Les deux fichiers ont reçu une réponse **200 OK** de PyPI.

## 8. Package publié

Le package est publié sous les informations suivantes :

  Élément           Valeur

---

  Nom PyPI          `billazy-movielens-client`
  Version publiée   `0.0.1`
  Module Python     `movies_sdk`
  Dépôt             PyPI

Page du projet :

https://pypi.org/project/billazy-movielens-client/

Page de la version 0.0.1 :

https://pypi.org/project/billazy-movielens-client/0.0.1/

## 9. Installation du SDK

Pour installer exactement la version publiée :

```powershell
pip install billazy-movielens-client==0.0.1
```

Pour installer la dernière version disponible :

```powershell
pip install --upgrade billazy-movielens-client
```

Pour vérifier les informations d'installation :

```powershell
pip show billazy-movielens-client
```

Pour vérifier que Python trouve le module :

```powershell
python -c "from movies_sdk import MovieClient, MovieConfig; print('SDK installé avec succès !')"
```

**Attention à la distinction entre les deux noms :**

- Nom utilisé par `pip` : `billazy-movielens-client`
- Nom utilisé dans les imports Python : `movies_sdk`

C'est normal : le nom de distribution PyPI peut être différent du nom du
module importé dans le code.

## 10. Exemple complet d'utilisation

Après installation :

```python
from movies_sdk import MovieClient, MovieConfig

# Configuration du client
config = MovieConfig(
    movie_base_url="https://movie-backend-mvwv.onrender.com"
)

# Création du client
client = MovieClient(config=config)

# Vérifier l'API
print("Health check :")
print(client.health_check())

# Récupérer le film numéro 1
print("\nFilm numéro 1 :")
movie = client.get_movie(1)
print(movie)

# Lister cinq films
print("\nListe des cinq premiers films :")
movies = client.list_movies(limit=5)
print(movies)

# Récupérer les statistiques
print("\nStatistiques :")
analytics = client.get_analytics()
print(analytics)
```

Le résultat attendu pour le film d'identifiant `1` correspond à **Toy
Story (1995)**, si l'API distante est disponible.

## 11. Bonnes pratiques pour les prochaines versions

Avant de publier une nouvelle version :

1. Modifier et tester le code du SDK.
2. Vérifier les imports et les dépendances.
3. Tester le SDK dans un environnement virtuel propre.
4. Mettre à jour la version dans `pyproject.toml` (par exemple
   `0.0.2`).
5. Supprimer les anciennes distributions locales.
6. Reconstruire avec `py -m build`.
7. Vérifier avec `py -m twine check dist/*`.
8. Publier avec Twine.
9. Vérifier la page PyPI et installer la nouvelle version dans un
   environnement propre.

Exemple pour préparer une version ultérieure :

```toml
[project]
name = "billazy-movielens-client"
version = "0.0.2"
```

PyPI n'autorise pas de remplacer une distribution déjà publiée avec le
même nom et la même version. Il faut donc incrémenter la version pour
chaque nouvelle publication.

---

## 12. État récapitulatif

---

  Étape                               État

---

  Base SQLite `movies.db`             Présente et vérifiée

  API FastAPI                         Déployée sur Render

  Routes principales                  Testées

  SDK Python `movies_sdk`             Créé

  Modèles Pydantic                    Intégrés

  Construction wheel et sdist         Réussie

  Validation Twine                    Réussie

  Configuration du token PyPI         Fonctionnelle

  Publication PyPI 0.0.1              Réussie --- HTTP 200

Installation avec `pip`             Commande préparée ; test
                                      indépendant à effectuer
---------------------------------------------------------------

**Publication confirmée :** `billazy-movielens-client==0.0.1`

**Page PyPI :** https://pypi.org/project/billazy-movielens-client/0.0.1/
