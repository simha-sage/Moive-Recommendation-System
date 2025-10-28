import pandas as pd

def load_ratings(file_path):
    """
    Load user ratings from a CSV file into a pandas DataFrame.

    Parameters:
    file_path (str): The path to the ratings CSV file.

    Returns:
    pd.DataFrame: A DataFrame containing user ratings with columns ['userId', 'movieId', 'rating'].
    """
    ratings = pd.read_csv(file_path)
    return ratings

def load_movies(file_path):
    """
    Load movie metadata from a CSV file into a pandas DataFrame.

    Parameters:
    file_path (str): The path to the movies CSV file.

    Returns:
    pd.DataFrame: A DataFrame containing movie metadata with columns ['movieId', 'title', 'genres'].
    """
    movies = pd.read_csv(file_path)
    return movies

def load_data(ratings_path, movies_path):
    """
    Load both ratings and movies data from their respective CSV files.

    Parameters:
    ratings_path (str): The path to the ratings CSV file.
    movies_path (str): The path to the movies CSV file.

    Returns:
    tuple: A tuple containing two DataFrames (ratings, movies).
    """
    ratings = load_ratings(ratings_path)
    movies = load_movies(movies_path)
    return ratings, movies