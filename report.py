from movie import Movie

SEPARATOR = "\n" + "-" * 30 + "\n"

def format_movie_report(movie: Movie) -> str:
    return f"""
    Title: {movie.title}
    Year: {movie.year}
    Genres: {", ".join(movie.genres)}
    Director: {movie.director}
    Actors: {", ".join(movie.actors)}
    Runtime: {movie.runtime} min
    IMDb rating: {movie.imdb_rating}

    Plot:
    {movie.plot}
    """

def display_menu() -> str:
    return """
    --------------------
        MovieVault
    --------------------

    1. Search movie
    2. View history
    3. Exit

    """


def view_history(history: list[Movie]) -> str:
    if not history: 
        return"No movies in history"
    return SEPARATOR.join(
        format_movie_report(movie) for movie in history
    )

