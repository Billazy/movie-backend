
"""SQLAlchemy models"""

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    Index
)
from sqlalchemy.orm import relationship

from database import Base


# --- Films ---

class Movie(Base):
    __tablename__ = "movies"

    movieId = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    genres = Column(String, nullable=True)

    ratings = relationship(
        "Rating",
        back_populates="movie"
    )

    tags = relationship(
        "Tag",
        back_populates="movie"
    )

    link = relationship(
        "Link",
        uselist=False,
        back_populates="movie"
    )


# --- Évaluations ---

class Rating(Base):
    __tablename__ = "ratings"

    userId = Column(Integer, primary_key=True)
    movieId = Column(
        Integer,
        ForeignKey("movies.movieId"),
        primary_key=True,
        nullable=False
    )

    rating = Column(Float, nullable=False)
    timestamp = Column(Integer, nullable=False)

    movie = relationship(
        "Movie",
        back_populates="ratings"
    )

    __table_args__ = (
        Index("ix_ratings_movieId", "movieId"),
    )


# --- Tags ---

class Tag(Base):
    __tablename__ = "tags"

    userId = Column(Integer, primary_key=True)
    movieId = Column(
        Integer,
        ForeignKey("movies.movieId"),
        primary_key=True,
        nullable=False
    )

    tag = Column(String, primary_key=True, nullable=False)
    timestamp = Column(Integer, nullable=False)

    movie = relationship(
        "Movie",
        back_populates="tags"
    )

    __table_args__ = (
        Index("ix_tags_movieId", "movieId"),
    )


# --- Liens IMDB / TMDB ---

class Link(Base):
    __tablename__ = "links"

    movieId = Column(
        Integer,
        ForeignKey("movies.movieId"),
        primary_key=True
    )

    imdbId = Column(String, nullable=True)
    tmdbId = Column(Integer, nullable=True)

    movie = relationship(
        "Movie",
        back_populates="link"
    )
