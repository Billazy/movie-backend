# %% Importer les modules et créer une session
from database import SessionLocal
from models import Movie, Rating, Tag, Link

db = SessionLocal()


## test de la configuration de la base de données 
## (.venv) PS D:\CineData-End-to-End\movie-backend\api> python -m pip install ipykernel
#%% Tester la récupération de quelques films
try:
    print("Session SQLAlchemy créée avec succès !")
    print(db)
finally:
    db.close()

## test de la configuration de la base de données 2  
#%% Créer une nouvelle session pour les tests
from sqlalchemy import text

with SessionLocal() as db:
    db.execute(text("SELECT 1"))
    print("Connexion à la base de données réussie !")

# %% Tester la récupération de quelques films
movies = db.query(Movie).limit(5).all()

if movies:
    for movie in movies:
        print(f"ID: {movie.movieId}, Titre: {movie.title}, Genres: {movie.genres}")
else:
    print("Aucun film trouvé dans la base de données.")

# %% Récupérer les films d'un genre spécifique (ex: Action)
action_movies = db.query(Movie).filter(Movie.genres.like("%Action%")).limit(5).all()

if action_movies:
    for movie in action_movies:
        print(f"[Action] ID: {movie.movieId}, Titre: {movie.title}")
else:
    print("Aucun film d'action trouvé.")
    
    
## Avec contains:
# %% Récupérer les films d'un genre spécifique (ex: Action)
action_movies = db.query(Movie).filter(Movie.genres.contains("Action")).limit(5).all()

if action_movies:
    for movie in action_movies:
        print(f"[Action] ID: {movie.movieId}, Titre: {movie.title}")
else:
    print("Aucun film d'action trouvé.")
    
    
### Une petite amélioration concernant ton filtre Action
# %% Recherche exacte du genre Action

with SessionLocal() as db:

    action_movies = (
        db.query(Movie)
        .filter(
            (Movie.genres == "Action") |
            (Movie.genres.like("Action|%")) |
            (Movie.genres.like("%|Action|%")) |
            (Movie.genres.like("%|Action"))
        )
        .limit(10)
        .all()
    )

    for movie in action_movies:
        print(movie.title, movie.genres)




# %% Tester la récupération des évaluations (ratings)
ratings = db.query(Rating).limit(5).all()

if ratings:
    for rating in ratings:
        print(f"User {rating.userId} a noté le film {rating.movieId} avec {rating.rating}/5")
else:
    print("Aucune évaluation trouvée.")

# %% Récupérer les films avec une note >= 4.0
high_rated_movies = (
    db.query(Movie.title, Rating.rating)
    .join(Rating, Movie.movieId == Rating.movieId)
    .filter(Rating.rating >= 4.0)
    .limit(5)
    .all()
)

if high_rated_movies:
    for title, rating in high_rated_movies:
        print(f"Film: {title}, Note: {rating}/5")
else:
    print("Aucun film avec une note >= 4 trouvé.")

# %% Tester la récupération des tags associés aux films
tags = db.query(Tag).limit(5).all()

if tags:
    for tag in tags:
        print(f"User {tag.userId} a tagué le film {tag.movieId} avec '{tag.tag}'")
else:
    print("Aucun tag trouvé.")

# %% Tester la récupération des liens (IMDB, TMDB)
links = db.query(Link).limit(5).all()

if links:
    for link in links:
        print(f"Film ID {link.movieId} → IMDB: {link.imdbId}, TMDB: {link.tmdbId}")
else:
    print("Aucun lien trouvé.")

# %% Fermer la session
db.close()