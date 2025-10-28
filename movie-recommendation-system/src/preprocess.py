import pandas as pd

def load_ratings(file_path):
    """Load user ratings from a CSV file."""
    ratings = pd.read_csv(file_path)
    return ratings

def load_movies(file_path):
    """Load movie metadata from a CSV file."""
    movies = pd.read_csv(file_path)
    return movies

def preprocess_ratings(ratings):
    """Preprocess the ratings data."""
    # Drop duplicates
    ratings = ratings.drop_duplicates()
    
    # Handle missing values
    ratings = ratings.dropna()
    
    return ratings

def preprocess_movies(movies):
    """Preprocess the movies data."""
    # Drop duplicates
    movies = movies.drop_duplicates()
    
    # Handle missing values
    movies = movies.dropna()
    
    return movies

def save_processed_data(ratings, movies, ratings_path, movies_path):
    """Save processed ratings and movies data to specified paths."""
    ratings.to_csv(ratings_path, index=False)
    movies.to_csv(movies_path, index=False)