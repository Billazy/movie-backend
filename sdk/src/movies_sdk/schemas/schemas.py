
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List
from pydantic import Field


# --- Schémas secondaires ---

class RatingBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    userId: int
    movieId: int
    rating: float
    timestamp: int


class TagBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    userId: int
    movieId: int
    tag: str
    timestamp: int


class LinkBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    imdbId: Optional[str] = None
    tmdbId: Optional[int] = None


# --- Schéma principal pour Movie ---

class MovieBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    movieId: int
    title: str
    genres: Optional[str] = None


class MovieDetailed(MovieBase):
    model_config = ConfigDict(from_attributes=True)

    ratings: List[RatingBase] = Field(default_factory=list)
    tags: List[TagBase] = Field(default_factory=list)
    link: Optional[LinkBase] = None


# --- Schéma pour liste de films (sans détails imbriqués) ---

class MovieSimple(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    movieId: int
    title: str
    genres: Optional[str] = None


# --- Pour les endpoints de /ratings et /tags si appelés seuls ---

class RatingSimple(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    userId: int
    movieId: int
    rating: float
    timestamp: int


class TagSimple(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    userId: int
    movieId: int
    tag: str
    timestamp: int


class LinkSimple(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    movieId: int
    imdbId: Optional[str] = None
    tmdbId: Optional[int] = None


class AnalyticsResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    movie_count: int
    rating_count: int
    tag_count: int
    link_count: int
