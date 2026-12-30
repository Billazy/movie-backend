# %% Importer les modules et créer une session

### Créer une seule session pour chaque groupe de tests, avec cette structure :
from database import SessionLocal
from models import Link, Movie, Rating, Tag


with SessionLocal() as db:

    # Tous les tests de cette session ici

    movies = db.query(Movie).limit(5).all()

    for movie in movies:
        print(movie.title)

# La session est automatiquement fermée ici.

### 2. Les tests complémentaires indispensables
### Test 1 — Vérifier le nombre d'enregistrements dans chaque table
# %% Compter les enregistrements

with SessionLocal() as db:

    print("Nombre de films :", db.query(Movie).count())
    print("Nombre de notes :", db.query(Rating).count())
    print("Nombre de tags :", db.query(Tag).count())
    print("Nombre de liens :", db.query(Link).count())
    
  # Ce test permet de vérifier que tes tables contiennent bien des données.
  
  
## Test 2 — Vérifier les valeurs manquantes

# %% Vérifier les valeurs manquantes

with SessionLocal() as db:

    print("Films sans titre :",
          db.query(Movie).filter(Movie.title.is_(None)).count())

    print("Films sans genres :",
          db.query(Movie).filter(Movie.genres.is_(None)).count())

    print("Notes sans valeur :",
          db.query(Rating).filter(Rating.rating.is_(None)).count())

    print("Tags sans texte :",
          db.query(Tag).filter(Tag.tag.is_(None)).count())

# Attention : un champ vide ("") n'est pas nécessairement identique à une valeur NULL.


## Test 3 — Vérifier les doublons. Pour les films :
# %% Rechercher les doublons de films

from sqlalchemy import func

with SessionLocal() as db:

    doublons = (
        db.query(Movie.movieId, func.count(Movie.movieId))
        .group_by(Movie.movieId)
        .having(func.count(Movie.movieId) > 1)
        .all()
    )

    print("Doublons de films :", doublons)

### Pour les évaluations, vérifie notamment si un même utilisateur a plusieurs évaluations pour un même film :

# %% Rechercher les doublons d'évaluations

with SessionLocal() as db:

    doublons = (
        db.query(
            Rating.userId,
            Rating.movieId,
            func.count()
        )
        .group_by(Rating.userId, Rating.movieId)
        .having(func.count() > 1)
        .all()
    )

    print("Doublons d'évaluations :", doublons)
    
    
### Test 4 — Vérifier les valeurs des notes
# Une note doit respecter l'échelle définie par ton jeu de données.
# Si tu utilises l'échelle MovieLens classique de 0,5 à 5 :

# %% Vérifier les notes hors limites

with SessionLocal() as db:

    notes_invalides = (
        db.query(Rating)
        .filter(
            (Rating.rating < 0.5) |
            (Rating.rating > 5)
        )
        .all()
    )

    print("Notes invalides :", len(notes_invalides))


# Tu peux également examiner les valeurs réellement présentes :
# %% Statistiques des notes

with SessionLocal() as db:

    stats = db.query(
        func.min(Rating.rating),
        func.max(Rating.rating),
        func.avg(Rating.rating)
    ).first()

    print("Note minimale :", stats[0])
    print("Note maximale :", stats[1])
    print("Note moyenne :", round(stats[2], 2) if stats[2] is not None else None)
    

## Test 5 — Vérifier la cohérence entre les tables
# %% Rechercher les évaluations sans film correspondant

with SessionLocal() as db:

    evaluations_orphelines = (
        db.query(Rating)
        .outerjoin(Movie, Rating.movieId == Movie.movieId)
        .filter(Movie.movieId.is_(None))
        .count()
    )

    print("Évaluations sans film correspondant :",
          evaluations_orphelines)

# Idem pour les tags et les liens, tu peux faire des tests similaires pour vérifier la cohérence entre les tables.
# %% Rechercher les références de films inexistants

with SessionLocal() as db:

    tags_orphelins = (
        db.query(Tag)
        .outerjoin(Movie, Tag.movieId == Movie.movieId)
        .filter(Movie.movieId.is_(None))
        .count()
    )

    liens_orphelins = (
        db.query(Link)
        .outerjoin(Movie, Link.movieId == Movie.movieId)
        .filter(Movie.movieId.is_(None))
        .count()
    )

    print("Tags sans film :", tags_orphelins)
    print("Liens sans film :", liens_orphelins)
    

## Test 6 — Calculer des statistiques par film
# %% Calculer la note moyenne et le nombre d'évaluations par film

with SessionLocal() as db:

    resultats = (
        db.query(
            Movie.title,
            func.avg(Rating.rating).label("note_moyenne"),
            func.count(Rating.rating).label("nombre_notes")
        )
        .join(Rating, Movie.movieId == Rating.movieId)
        .group_by(Movie.movieId, Movie.title)
        .having(func.count(Rating.rating) >= 20)
        .order_by(func.avg(Rating.rating).desc())
        .limit(10)
        .all()
    )

    for film, moyenne, nombre in resultats:
        print(
            f"{film} | "
            f"Note moyenne : {moyenne:.2f} | "
            f"Nombre de notes : {nombre}"
        )

## 6 Bis : Expérimentation : comparer plusieurs seuils
#Tester 3 seuils : 5, 20 et 50 évaluations.
# %% Comparer les classements selon le nombre minimal de notes

with SessionLocal() as db:

    for seuil in [5, 20, 50]:

        print(f"\n===== Minimum {seuil} évaluations =====")

        resultats = (
            db.query(
                Movie.title,
                func.avg(Rating.rating).label("note_moyenne"),
                func.count(Rating.rating).label("nombre_notes")
            )
            .join(Rating, Movie.movieId == Rating.movieId)
            .group_by(Movie.movieId, Movie.title)
            .having(func.count(Rating.rating) >= seuil)
            .order_by(func.avg(Rating.rating).desc())
            .limit(5)
            .all()
        )

        for film, moyenne, nombre in resultats:
            print(
                f"{film} | "
                f"Moyenne : {moyenne:.2f} | "
                f"Notes : {nombre}"
            )

## Prochaine étape : calculer le classement pondéré
# %% Classement avec moyenne pondérée

with SessionLocal() as db:

    # Moyenne générale de toutes les évaluations
    moyenne_generale = db.query(
        func.avg(Rating.rating)
    ).scalar()

    # Nombre minimal de notes
    seuil = 50

    resultats = (
        db.query(
            Movie.title,
            func.avg(Rating.rating).label("moyenne"),
            func.count(Rating.rating).label("nombre_notes")
        )
        .join(Rating, Movie.movieId == Rating.movieId)
        .group_by(Movie.movieId, Movie.title)
        .having(func.count(Rating.rating) >= seuil)
        .all()
    )

    classement = []

    for film, moyenne, nombre in resultats:

        score = (
            (nombre / (nombre + seuil)) * moyenne
            +
            (seuil / (nombre + seuil)) * moyenne_generale
        )

        classement.append((film, moyenne, nombre, score))

    classement.sort(key=lambda x: x[3], reverse=True)

    for film, moyenne, nombre, score in classement[:10]:

        print(
            f"{film} | "
            f"Moyenne : {moyenne:.2f} | "
            f"Notes : {nombre} | "
            f"Score pondéré : {score:.3f}"
        )

### 8 Vérifier également la structure de ta base SQLite
# %% Vérifier les tables SQLite

from sqlalchemy import text

with SessionLocal() as db:

    tables = db.execute(text("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
    """)).all()

    for table in tables:
        print(table[0])

# Tu peux aussi examiner la structure de chaque table :
# %% Examiner la structure de la table movies

with SessionLocal() as db:

    colonnes = db.execute(
        text("PRAGMA table_info(movies)")
    ).all()

    for colonne in colonnes:
        print(colonne)

### 9 Tester les opérations CRUD
# %% Exemple de transaction de test

with SessionLocal() as db:

    try:
        # Effectuer ici une opération de test

        db.flush()

        print("Opération exécutée avec succès.")

    except Exception as e:
        print("Erreur :", e)

    finally:
        db.rollback()
        print("Transaction annulée.")
# Ces tests sont importants si ton backend doit permettre de gérer les films.

#Précaution : fais-les sur une base de test, pas directement sur ta base de données contenant tes données réelles.

#Pour éviter de conserver les modifications pendant un test, SQLAlchemy permet d'utiliser une transaction avec rollback().


#%%



