from api import movie_from_api_data


def sample_api_data() -> dict:
    return {
        "Title": "Interstellar",
        "Year": "2014",
        "Genre": "Adventure, Drama, Sci-Fi",
        "Director": "Christopher Nolan",
        "Actors": "Matthew McConaughey, Anne Hathaway",
        "Runtime": "169 min",
        "imdbRating": "8.7",
        "Plot": "A team of explorers travel through a wormhole.",
        "Poster": "https://example.com/poster.jpg",
    }


def test_movie_from_api_data():
    data = sample_api_data()

    movie = movie_from_api_data(data)

    assert movie.title == "Interstellar"
    assert movie.year == 2014
    assert movie.genres == ["Adventure", "Drama", "Sci-Fi"]
    assert movie.director == "Christopher Nolan"
    assert movie.actors == ["Matthew McConaughey", "Anne Hathaway"]
    assert movie.runtime == 169
    assert movie.imdb_rating == 8.7
    assert movie.plot == "A team of explorers travel through a wormhole."
    assert movie.poster == "https://example.com/poster.jpg"