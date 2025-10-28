import pytest
import pandas as pd
from src.load_data import load_ratings, load_movies
from src.preprocess import preprocess_data

def test_load_ratings():
    ratings = load_ratings('data/raw/ratings.csv')
    assert isinstance(ratings, pd.DataFrame), "Loaded ratings should be a DataFrame"
    assert not ratings.empty, "Ratings DataFrame should not be empty"
    assert set(ratings.columns) == {'userId', 'movieId', 'rating'}, "Columns in ratings DataFrame are incorrect"

def test_load_movies():
    movies = load_movies('data/raw/movies.csv')
    assert isinstance(movies, pd.DataFrame), "Loaded movies should be a DataFrame"
    assert not movies.empty, "Movies DataFrame should not be empty"
    assert set(movies.columns) == {'movieId', 'title', 'genres'}, "Columns in movies DataFrame are incorrect"

def test_preprocess_data():
    ratings = load_ratings('data/raw/ratings.csv')
    processed_data = preprocess_data(ratings)
    assert isinstance(processed_data, pd.DataFrame), "Processed data should be a DataFrame"
    assert not processed_data.empty, "Processed data should not be empty"
    assert 'userId' in processed_data.columns, "Processed data should contain userId"
    assert 'movieId' in processed_data.columns, "Processed data should contain movieId"
    assert 'rating' in processed_data.columns, "Processed data should contain rating"