import pytest
from flask import json
from datetime import datetime
from api import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_endpoint_index(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json == {"message": "Welcome to the Movie API"}


def test_endpoint_get_movies(client):
    response = client.get("/movies")
    assert response.status_code == 200


def test_endpoint_get_movie(client):
    response = client.get("/movies/1")
    assert response.status_code == 200


def test_get_movies_with_sort_by(client):
    response = client.get("/movies?sort_by=score")
    assert response.status_code == 200


def test_get_movies_with_sort_order(client):
    response = client.get("/movies?sort_by=title&sort_order=desc")
    assert response.status_code == 200


def test_get_movies_with_search(client):
    response = client.get("/movies?search=Avatar")
    assert response.status_code in [200, 404]


def test_get_movies_invalid_sort_by(client):
    response = client.get("/movies?sort_by=invalid")
    assert response.status_code == 400
    assert response.json == {"error": "Invalid sort_by parameter"}


def test_get_movies_invalid_sort_order(client):
    response = client.get("/movies?sort_order=invalid")
    assert response.status_code == 400
    assert response.json == {"error": "Invalid sort_order parameter"}


def test_create_movie_success(client):
    new_movie = {
        "title": "Test Movie",
        "release_date": "01/15/2024",
        "genre": "Action",
        "overview": "A test movie",
        "status": "Released",
        "budget": 100000000,
        "revenue": 200000000,
        "country": "US",
        "language": "English",
        "orig_title": "Test Movie"
    }
    response = client.post("/movies", json=new_movie)
    assert response.status_code == 201
    assert response.json["success"] == True


def test_create_movie_invalid_date_format(client):
    new_movie = {
        "title": "Test Movie",
        "release_date": "2024-01-15",
        "genre": "Action",
        "country": "US",
        "language": "English"
    }
    response = client.post("/movies", json=new_movie)
    assert response.status_code == 400
    assert response.json == {
        "error": "Invalid release_date format. Please use MM/DD/YYYY"}


def test_delete_movie_success(client):
    new_movie = {
        "title": "Movie to Delete",
        "release_date": "01/15/2024",
        "genre": "Drama",
        "country": "US",
        "language": "English"
    }
    create_response = client.post("/movies", json=new_movie)
    movie_id = create_response.json["movie"]["id"]

    response = client.delete(f"/movies/{movie_id}")
    assert response.status_code == 200
    assert response.json == {"message": "Movie deleted"}


def test_delete_movie_not_found(client):
    response = client.delete("/movies/99999")
    assert response.status_code == 404
    assert response.json == {"error": "Movie could not be deleted"}


def test_get_movies_by_country_invalid_sort_by(client):
    response = client.get("/countries/US?sort_by=invalid&sort_order=asc")
    assert response.status_code == 400
    assert response.json == {"error": "Invalid sort_by parameter"}


def test_get_movies_by_country_invalid_sort_order(client):
    response = client.get("/countries/US?sort_by=title&sort_order=invalid")
    assert response.status_code == 400
    assert response.json == {"error": "Invalid sort_order parameter"}
