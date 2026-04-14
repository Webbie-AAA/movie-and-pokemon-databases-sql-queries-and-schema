"""A script to import all of the movies in imdb_movies.csv into the database"""

import csv
import psycopg2


def load_csv(filename: str) -> list[dict]:
    """Load CSV file and return list of dictionaries"""
    movies = []

    with open(filename) as f:
        for line in csv.DictReader(f):
            movies.append(line)

    return movies


def import_movies_to_database(movies: list[dict]) -> None:
    """Import movies from list of dictionaries into the database"""

    conn = psycopg2.connect(
        dbname="movies",
    )
    cursor = conn.cursor()

    for movie in movies:
        print(f"Importing: {movie['names']}")

    conn.commit()
    cursor.close()
    conn.close()

    print(f"Done! Processed {len(movies)} movies")


if __name__ == "__main__":
    movies = load_csv("movies.csv")
    import_movies_to_database(movies)
