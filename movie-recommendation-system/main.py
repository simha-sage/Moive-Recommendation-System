import pandas as pd
from src.load_data import load_ratings, load_movies
from src.preprocess import preprocess_data
from src.model import train_model
from src.evaluate import evaluate_model
from src.recommend import get_recommendations

def main():
    # Load the raw data
    ratings = load_ratings('data/raw/ratings.csv')
    movies = load_movies('data/raw/movies.csv')
    
    # Preprocess the data
    processed_data = preprocess_data(ratings, movies)
    
    # Train the model
    model = train_model(processed_data)
    
    # Evaluate the model
    rmse = evaluate_model(model, processed_data)
    print(f'RMSE: {rmse}')
    
    # Get recommendations for a specific user
    user_id = 1  # Example user ID
    recommendations = get_recommendations(model, user_id)
    print(f'Recommendations for User {user_id}: {recommendations}')

if __name__ == '__main__':
    main()