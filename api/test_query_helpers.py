# %% Importer les modules et créer une session

### Créer une seule session pour chaque groupe de tests, avec cette structure :
from api.models import Movie
from database import SessionLocal
from query_helpers import *


with SessionLocal() as db:
  movie = get_movie(db, movie_id=1)
  print(f"Film récupéré : {movie.title} (ID: {movie.movieId})")

# %% test de la fonction get_movies avec filtres
with SessionLocal() as db:
    movies = get_movies(db, skip=0, limit=5, title="Toy", genre="Adventure")
    for movie in movies:
        print(f"Film : {movie.title} (ID: {movie.movieId}, Genres: {movie.genres})")

# %% La fonction get_rating
with SessionLocal() as db:  
    rating = get_rating(db, user_id=1, movie_id=1)
    if rating:
        print(f"Évaluation récupérée : User {rating.userId} a noté le film {rating.movieId} avec {rating.rating}")
    else:
        print("Aucune évaluation trouvée pour cet utilisateur et ce film.")

# %% fonction get_ratings avec filtres
with SessionLocal() as db:
    ratings = get_ratings(db, skip=0, limit=10, min_rating=3.5)
    for rating in ratings:
        print(f"User {rating.userId} a noté le film {rating.movieId} avec {rating.rating}")

# %% Pour User 1 la fonction get_ratings avec filtre user_id
with SessionLocal() as db:
    ratings = get_ratings(db, skip=0, limit=10, min_rating=3.5, user_id=1)
    for rating in ratings:
        print(f"User {rating.userId} a noté le film {rating.movieId} avec {rating.rating}")

# %% la fonction get_tags avec filtres
with SessionLocal() as db:
    tags = get_tag(db, user_id=2, movie_id=60756, tag_text="funny")
    if tags:
        print(f"User {tags.userId} a ajouté le tag '{tags.tag}' au film {tags.movieId}")
    else:
        print("Aucun tag trouvé pour cet utilisateur et ce film.")

# %% Le nombre de films
with SessionLocal() as db:
    n_movies = get_movie_count(db)
    print(f"Nombre total de films dans la base de données : {n_movies}")

# %% pour la fonction get_tags 
with SessionLocal() as db:
  n_tags = get_tag_count(db)
  print(f"Nombre total de tags dans la base de données : {n_tags}")

# %% Nombre de links
with SessionLocal() as db:
  n_links = get_link_count(db)
  print(f"Nombre total de liens dans la base de données : {n_links}")

# %%
