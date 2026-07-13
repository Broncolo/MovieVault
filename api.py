import os

import requests
from dotenv import load_dotenv

from exceptions import ApiError, MovieNotFoundError
from movie import Movie

load_dotenv()

API_KEY = os.getenv("OMDB_API_KEY")
BASE_URL = "https://www.omdbapi.com/"


def fetch_movie_data(title: str) -> dict:
    url = BASE_URL
    params = {
        "t": title,
        "apikey": API_KEY,
    }
    response = requests.get(url, params = params, timeout = 10)
    if response.status_code != 200:
        raise ApiError("Unable to fetch data from OMDb.")
    data = response.json()
    if data["Response"] == "False":
        raise MovieNotFoundError(data["Error"])
    return data



def movie_from_api_data(data: dict) -> Movie:
    return Movie(
        title= data["Title"],
        year= int(data["Year"]),
        genres= data["Genre"].split(", "),
        director= data["Director"],
        actors= data["Actors"].split(", "),
        runtime= int(data["Runtime"].replace(" min", "")),
        imdb_rating= float(data["imdbRating"]),
        plot= data["Plot"],
        poster= data["Poster"]
    )