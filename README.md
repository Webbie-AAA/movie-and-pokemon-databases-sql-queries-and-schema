# Movie & Pokémon Databases — SQL Schema, Queries & Flask API

Two database projects in one repo: a relational schema and SQL query set for a Pokémon dataset, and a Flask REST API backed by a movie database. Together they demonstrate SQL schema design, complex querying, and connecting a Python web application to a live PostgreSQL database.

## Tech Stack

- **Backend:** Python, Flask
- **Database:** PostgreSQL (via psycopg2-binary)
- **Testing:** pytest
- **Other:** requests, pylint

## Project Structure

```
movie-and-pokemon-databases-sql-queries-and-schema/
├── pokemon/          # SQL schema design and analytical queries on Pokémon data
├── movie_api/        # Flask REST API connected to a movie PostgreSQL database
├── requirements.txt
└── .pylintrc / .eslintrc.json / .prettierrc
```

## Features

**Pokémon (SQL focus)**
- Normalised relational schema design for Pokémon data
- Complex queries: JOINs, subqueries, GROUP BY, CASE statements, aggregation

**Movie API (Flask + PostgreSQL)**
- REST endpoints to query and retrieve movie records
- Connected to a live PostgreSQL database via psycopg2
- Error handling with correct HTTP status codes
- Tests written with pytest

## Setup

```bash
git clone https://github.com/Webbie-AAA/movie-and-pokemon-databases-sql-queries-and-schema
cd movie-and-pokemon-databases-sql-queries-and-schema
pip install -r requirements.txt
```

Set the following environment variables:

```
DB_HOST=<your-postgres-host>
DB_NAME=<your-db-name>
DB_USER=<your-db-user>
DB_PASSWORD=<your-db-password>
```

Run the API:

```bash
python movie_api/app.py
```

## Tests

```bash
pytest
```

## Context

Built as part of the Sigma Labs Data Engineering Training Programme (Dec 2025 – Feb 2026).
