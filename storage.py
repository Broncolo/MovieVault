import json

from movie import Movie


def save_to_history(movie: Movie) -> None:
    history = load_history()
    history.append(movie)

    history_data = [movie_to_dict(movie) for movie in history]

    with open("history.json", "w", encoding="utf-8") as file:
        json.dump(history_data, file, indent=4, ensure_ascii=False)


def load_history() -> list[Movie]:
    try:
        with open("history.json", "r", encoding="utf-8") as file:
            data: list[dict] = json.load(file)
            movies = [movie_from_dict(movie_data) for movie_data in data]
            return movies
    except FileNotFoundError:
        return []



def movie_to_dict(movie: Movie) -> dict:
    return {
        "title": movie.title,
        "year": movie.year,
        "genres": movie.genres,
        "director": movie.director,
        "actors": movie.actors,
        "runtime": movie.runtime,
        "imdb_rating": movie.imdb_rating,
        "plot": movie.plot,
        "poster": movie.poster
    }


def movie_from_dict(data: dict) -> Movie:
    return Movie(
        title=data["title"],
        year=data["year"],
        genres=data["genres"],
        director=data["director"],
        actors=data["actors"],
        runtime=data["runtime"],
        imdb_rating=data["imdb_rating"],
        plot=data["plot"],
        poster=data["poster"],
    )