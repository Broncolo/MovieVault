# 🎬 MovieVault

MovieVault is a command-line application written in Python that allows users to search for movies using the OMDb API, display detailed information, and save search history locally.

## Features

- Search movies by title
- Display detailed movie information
- Save movie history to a JSON file
- View previously searched movies
- Custom exception handling
- Unit tests with pytest

---

## Technologies

- Python 3.14
- requests
- python-dotenv
- pytest
- JSON

---

## Project Structure

```
MovieVault/
│
├── main.py
├── api.py
├── movie.py
├── report.py
├── storage.py
├── exceptions.py
│
├── tests/
│   ├── test_api.py
│   ├── test_movie.py
│   └── test_storage.py
│
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Move into the project directory:

```bash
cd MovieVault
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file based on `.env.example`.

```
OMDB_API_KEY=your_api_key_here
```

You can obtain a free API key from:

https://www.omdbapi.com/apikey.aspx

---

## Running the application

```bash
python main.py
```

---

## Running tests

```bash
pytest
```

---

## Example

```
Title: Interstellar
Year: 2014
Genres: Adventure, Drama, Sci-Fi
Director: Christopher Nolan
Actors: Matthew McConaughey, Anne Hathaway
Runtime: 169 min
IMDb rating: 8.7
```

---

## What I learned

This project helped me practice:

- dataclasses
- working with REST APIs
- JSON serialization
- project architecture
- separation of concerns
- custom exceptions
- unit testing with pytest
- type hints
- environment variables