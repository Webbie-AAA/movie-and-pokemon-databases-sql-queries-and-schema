-- This file contains all of the SQL commands to create the database, tables and relationships for the Movies Database
DROP DATABASE movies;
CREATE DATABASE movies;
\c movies;

CREATE TABLE country(
    id INTEGER GENERATED ALWAYS AS IDENTITY,
    country_name VARCHAR,
    PRIMARY KEY (id)
);

CREATE TABLE genre(
    id INTEGER GENERATED ALWAYS AS IDENTITY,
    genre_name VARCHAR,
    PRIMARY KEY (id)
);

CREATE TABLE language(
    id INTEGER GENERATED ALWAYS AS IDENTITY,
    language_name VARCHAR,
    PRIMARY KEY (id)
);


CREATE TABLE movie(
    id INTEGER GENERATED ALWAYS AS IDENTITY,
    title VARCHAR,
    release_date DATE,
    score REAL,
    overview VARCHAR,
    orig_title VARCHAR,
    movie_status VARCHAR,
    language_id INTEGER NOT NULL,
    budget REAL,
    revenue REAL,
    country_id INTEGER NOT NULL,
    FOREIGN KEY (language_id) REFERENCES language(id),
    FOREIGN KEY (country_id) REFERENCES country(id),
    PRIMARY KEY (id)
);

CREATE TABLE movie_genres(
    id BIGINT GENERATED ALWAYS AS IDENTITY,
    movie_id INTEGER NOT NULL,
    genre_id INTEGER NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY (movie_id) REFERENCES movie(id),
    FOREIGN KEY (genre_id) REFERENCES genre(id),
    UNIQUE(movie_id, genre_id)
);


