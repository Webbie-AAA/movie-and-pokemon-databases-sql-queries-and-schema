

from typing import Any
from psycopg2 import connect
from psycopg2.extensions import connection
from psycopg2.extras import RealDictCursor
from datetime import date


def get_db_connection() -> connection:
    """Returns a live connection from the database."""
    return connect(dbname="movies", cursor_factory=RealDictCursor)
    ...


def get_movie_by_id(conn: connection, movie_id: int) -> dict[str, Any]:
    """Returns details of a single movie based on ID."""
    with conn.cursor() as cur:
        query = """
        SELECT * FROM movie
        WHERE movie.id = %(movie_id)s
    """
        cur.execute(query, {"movie_id": movie_id})
        row = cur.fetchone()

    return dict(row)
    ...


def insert_new_language(conn: connection, language_name: str) -> int:
    """Inserts a new language into the database, returning its ID."""
    with conn.cursor() as curr:
        query = """INSERT INTO language (language_name)
        VALUES (%(language_name)s)
        RETURNING id"""
        curr.execute(query, {"language_name": language_name})

        result = curr.fetchone()
        new_id = result['id']

        conn.commit()
    return new_id
    ...


def get_movies(conn: connection, search: str = None,
               sort_by: str = None, sort_order: str = None) -> list[dict]:
    """Returns a list of movie information based on specified parameters"""
    with conn.cursor() as cur:
        query = """SELECT * FROM movie"""
        params = []
        if search:
            query += """ WHERE title ILIKE %s"""
            params.append(f"%{search}%")
        if sort_by:
            allowed_columns = ['title', 'release_date',
                               'score', 'budget', 'revenue']
            if sort_by not in allowed_columns:
                raise ValueError(f"Invalid sort_by column: {sort_by}")
            query += f""" ORDER BY {sort_by}"""
            if sort_order:
                query += f""" {sort_order.upper()}"""
        cur.execute(query, params)
        rows = cur.fetchall()
    return [dict(row) for row in rows]
    ...


def create_movie(conn: connection, title: str, release_date: date,
                 genre: str, overview: str, status: str, budget: int,
                 revenue: int, country: str, language: str, orig_title) -> dict:
    """Insert a new movie into the database and return the created movie data."""
    with conn.cursor() as cur:
        cur.execute(
            "SELECT id FROM country WHERE country_name = %s", (country,))
        country_result = cur.fetchone()
        country_id = country_result['id'] if country_result else None

        cur.execute(
            "SELECT id FROM language WHERE language_name = %s", (language,))
        language_result = cur.fetchone()
        language_id = language_result['id'] if language_result else None

        query = """
            INSERT INTO movie 
                (title, release_date, overview, orig_title, movie_status, 
                 budget, revenue, country_id, language_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            RETURNING *
        """

        params = [title, release_date, overview, orig_title, status,
                  budget, revenue, country_id, language_id]

        cur.execute(query, params)
        new_movie = cur.fetchone()

        cur.execute("SELECT id FROM genre WHERE genre_name = %s", (genre,))
        genre_result = cur.fetchone()
        if genre_result:
            genre_id = genre_result['id']

            cur.execute(
                "INSERT INTO movie_genres (movie_id, genre_id) VALUES (%s, %s)",
                (new_movie['id'], genre_id)
            )

        conn.commit()

    return dict(new_movie)


def delete_movie(conn: connection, movie_id: int) -> bool:
    """Delete a movie from the database by ID. Returns True if successful, False if not found."""
    with conn.cursor() as cur:
        cur.execute("DELETE FROM movie_genres WHERE movie_id = %s", (movie_id,))
        query = "DELETE FROM movie WHERE id = %s"
        cur.execute(query, (movie_id,))
        rows_deleted = cur.rowcount
        conn.commit()
    return rows_deleted > 0
    ...


def get_movies_by_genre(conn: connection, genre_id: int) -> list[dict[str, Any]]:
    """Get all movies that belong to a specific genre."""
    with conn.cursor() as cur:
        query = """
            SELECT m.* 
            FROM movie m
            INNER JOIN movie_genres mg ON m.id = mg.movie_id
            WHERE mg.genre_id = %s
        """

        cur.execute(query, (genre_id,))
        rows = cur.fetchall()

    return [dict(row) for row in rows]


def get_movie_by_country(conn: connection, country_code, sort_by: str = None,
                         sort_order: str = None) -> list[dict]:
    """Get all movies from a specific country, with optional sorting."""
    with conn.cursor() as cur:
        query = """SELECT * FROM movie WHERE country_id = %s"""
        params = [country_code]

        if sort_by:

            allowed_columns = ['id', 'title',
                               'release_date', 'score', 'budget', 'revenue']
            if sort_by not in allowed_columns:
                raise ValueError(f"Invalid sort_by column: {sort_by}")

            query += f""" ORDER BY {sort_by}"""

            if sort_order:

                if sort_order.upper() not in ['ASC', 'DESC']:
                    raise ValueError(f"Invalid sort_order: {sort_order}")
                query += f""" {sort_order.upper()}"""

        cur.execute(query, params)
        rows = cur.fetchall()

    return [dict(row) for row in rows]


if __name__ == "__main__":

    with get_db_connection() as conn:
        rows = get_movie_by_id(conn, 1)
        id = insert_new_language(conn, "Welsh")
        movie_row = get_movies(conn)
        print(movie_row)
