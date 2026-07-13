from dataclasses import dataclass


@dataclass
class Movie:
    title: str
    year: int
    genres: list[str]
    director: str
    actors: list[str]
    runtime: int
    imdb_rating: float
    plot: str
    poster: str