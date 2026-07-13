from movie import Movie
from storage import movie_from_dict, movie_to_dict


def sample_dict_data() -> dict:
    return {
        "title": "Interstellar",
        "year": 2014,
        "genres": ["Adventure", "Drama", "Sci-Fi"],
        "director": "Christopher Nolan",
        "actors": ["Matthew McConaughey", "Anne Hathaway"],
        "runtime": 169,
        "imdb_rating": 8.7,
        "plot": "A team of explorers travel through a wormhole.",
        "poster": "https://example.com/poster.jpg",
    }


def sample_movie_data() -> Movie:
    return Movie(
        title="Interstellar",
        year=2014,
        genres=["Adventure", "Drama", "Sci-Fi"],
        director="Christopher Nolan",
        actors=["Matthew McConaughey", "Anne Hathaway"],
        runtime=169,
        imdb_rating=8.7,
        plot="A team of explorers travel through a wormhole.",
        poster="https://example.com/poster.jpg",
    )


def test_movie_from_dict():
    data = sample_dict_data()

    movie = movie_from_dict(data)

    assert movie.title == "Interstellar"
    assert movie.year == 2014
    assert movie.genres == ["Adventure", "Drama", "Sci-Fi"]
    assert movie.director == "Christopher Nolan"
    assert movie.actors == ["Matthew McConaughey", "Anne Hathaway"]
    assert movie.runtime == 169
    assert movie.imdb_rating == 8.7
    assert movie.plot == "A team of explorers travel through a wormhole."
    assert movie.poster == "https://example.com/poster.jpg"


def test_movie_to_dict():
    movie = sample_movie_data()

    data = movie_to_dict(movie)

    assert data["title"] == "Interstellar"
    assert data["year"] == 2014
    assert data["genres"] == ["Adventure", "Drama", "Sci-Fi"]
    assert data["director"] == "Christopher Nolan"
    assert data["actors"] == ["Matthew McConaughey", "Anne Hathaway"]
    assert data["runtime"] == 169
    assert data["imdb_rating"] == 8.7
    assert data["plot"] == "A team of explorers travel through a wormhole."
    assert data["poster"] == "https://example.com/poster.jpg"