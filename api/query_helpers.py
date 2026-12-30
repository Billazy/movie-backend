
"""SQLAlchemy 2.x Query Functions for MovieLens API"""

from typing import Optional

from sqlalchemy import select, func, or_
from sqlalchemy.orm import Session

import models


# ============================================================
# FILMS
# ============================================================

def get_movie(db: Session, movie_id: int):
    """Récupère un film par son ID."""

    stmt = select(models.Movie).where(
        models.Movie.movieId == movie_id
    )

    return db.scalars(stmt).first()


def get_movies(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    title: Optional[str] = None,
    genre: Optional[str] = None
):
    """Récupère une liste de films avec filtres optionnels."""

    stmt = select(models.Movie)

    # Filtre par titre (recherche partielle, insensible à la casse)
    if title and title.strip():
        stmt = stmt.where(
            models.Movie.title.ilike(f"%{title.strip()}%")
        )

    # Filtre par genre complet
    if genre and genre.strip():
        genre = genre.strip()

        stmt = stmt.where(
            or_(
                models.Movie.genres == genre,
                models.Movie.genres.like(f"{genre}|%"),
                models.Movie.genres.like(f"%|{genre}|%"),
                models.Movie.genres.like(f"%|{genre}")
            )
        )

    stmt = (
        stmt
        .order_by(models.Movie.movieId)
        .offset(skip)
        .limit(limit)
    )

    return db.scalars(stmt).all()


# ============================================================
# ÉVALUATIONS (RATINGS)
# ============================================================

def get_rating(db: Session, user_id: int, movie_id: int):
    """Récupère une évaluation par utilisateur et film."""

    stmt = select(models.Rating).where(
        models.Rating.userId == user_id,
        models.Rating.movieId == movie_id
    )

    return db.scalars(stmt).first()


def get_ratings(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    movie_id: Optional[int] = None,
    user_id: Optional[int] = None,
    min_rating: Optional[float] = None
):
    """Récupère une liste d'évaluations avec filtres optionnels."""

    stmt = select(models.Rating)

    if movie_id is not None:
        stmt = stmt.where(
            models.Rating.movieId == movie_id
        )

    if user_id is not None:
        stmt = stmt.where(
            models.Rating.userId == user_id
        )

    if min_rating is not None:
        stmt = stmt.where(
            models.Rating.rating >= min_rating
        )

    stmt = (
        stmt
        .order_by(
            models.Rating.movieId,
            models.Rating.userId
        )
        .offset(skip)
        .limit(limit)
    )

    return db.scalars(stmt).all()


# ============================================================
# TAGS
# ============================================================

def get_tag(
    db: Session,
    user_id: int,
    movie_id: int,
    tag_text: str
):
    """Récupère un tag par utilisateur, film et texte."""

    stmt = select(models.Tag).where(
        models.Tag.userId == user_id,
        models.Tag.movieId == movie_id,
        models.Tag.tag == tag_text
    )

    return db.scalars(stmt).first()


def get_tags(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    movie_id: Optional[int] = None,
    user_id: Optional[int] = None
):
    """Récupère une liste de tags avec filtres optionnels."""

    stmt = select(models.Tag)

    if movie_id is not None:
        stmt = stmt.where(
            models.Tag.movieId == movie_id
        )

    if user_id is not None:
        stmt = stmt.where(
            models.Tag.userId == user_id
        )

    stmt = (
        stmt
        .order_by(
            models.Tag.movieId,
            models.Tag.userId,
            models.Tag.tag
        )
        .offset(skip)
        .limit(limit)
    )

    return db.scalars(stmt).all()


# ============================================================
# LIENS IMDB / TMDB
# ============================================================

def get_link(db: Session, movie_id: int):
    """Récupère les liens IMDB et TMDB d'un film."""

    stmt = select(models.Link).where(
        models.Link.movieId == movie_id
    )

    return db.scalars(stmt).first()


def get_links(db: Session, skip: int = 0, limit: int = 100):
    """Récupère une liste paginée de liens IMDB et TMDB."""

    stmt = (
        select(models.Link)
        .order_by(models.Link.movieId)
        .offset(skip)
        .limit(limit)
    )

    return db.scalars(stmt).all()


# ============================================================
# REQUÊTES ANALYTIQUES
# ============================================================

def get_movie_count(db: Session):
    """Retourne le nombre total de films."""

    stmt = select(func.count()).select_from(models.Movie)

    return db.scalar(stmt)


def get_rating_count(db: Session):
    """Retourne le nombre total d'évaluations."""

    stmt = select(func.count()).select_from(models.Rating)

    return db.scalar(stmt)


def get_tag_count(db: Session):
    """Retourne le nombre total de tags."""

    stmt = select(func.count()).select_from(models.Tag)

    return db.scalar(stmt)


def get_link_count(db: Session):
    """Retourne le nombre total de liens."""

    stmt = select(func.count()).select_from(models.Link)

    return db.scalar(stmt)
