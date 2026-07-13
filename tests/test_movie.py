from storage import movie_from_dict
from report import format_movie_report


def sample_movie_data() -> dict:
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


def test_format_movie_report():
    data = sample_movie_data()
    movie = movie_from_dict(data)
    report = format_movie_report(movie)
    assert isinstance(report, str)
    assert "Interstellar" in report
    assert "2014" in report
    assert "Christopher Nolan" in report
    assert "169 min" in report
    assert "Adventure, Drama, Sci-Fi" in report


