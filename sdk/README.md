
# Movies SDK

Python SDK for interacting with the MovieLens API.

## Installation

Install the SDK:

```bash
pip install movies-sdk
```

With Pandas support:

```bash
pip install "movies-sdk[pandas]"
```

## Usage

```python
from movies_sdk import MovieClient, MovieConfig

config = MovieConfig(
    movie_base_url="https://movie-backend-mvwv.onrender.com"
)

client = MovieClient(config=config)

# Health check
print(client.health_check())

# Get a movie
movie = client.get_movie(1)
print(movie)

# List movies
movies = client.list_movies(limit=5)
print(movies)

# Get analytics
analytics = client.get_analytics()
print(analytics)
```

## Pandas

```python
movies_df = client.list_movies(
    limit=5,
    output_format="pandas"
)

print(movies_df)
```

## License

MIT
