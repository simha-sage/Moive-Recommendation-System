# src/recommend.py

import pandas as pd
from surprise import SVD, Dataset, Reader
from surprise.model_selection import train_test_split

class MovieRecommender:
    def __init__(self, ratings_file, movies_file):
        self.ratings_file = ratings_file
        self.movies_file = movies_file
        self.model = None
        self.trainset = None

    def load_data(self):
        # Load the ratings data
        ratings = pd.read_csv(self.ratings_file)
        reader = Reader(rating_scale=(1, 5))
        data = Dataset.load_from_df(ratings[['userId', 'movieId', 'rating']], reader)
        return data

    def train_model(self):
        data = self.load_data()
        self.trainset, _ = train_test_split(data, test_size=0.2)
        self.model = SVD()
        self.model.fit(self.trainset)

    def get_recommendations(self, user_id, num_recommendations=5):
        # Get a list of all movie IDs
        all_movie_ids = self.trainset.all_items()
        # Predict ratings for all movies for the given user
        predictions = [self.model.predict(user_id, movie_id) for movie_id in all_movie_ids]
        # Sort predictions by estimated rating
        predictions.sort(key=lambda x: x.est, reverse=True)
        # Get the top N movie recommendations
        top_n = predictions[:num_recommendations]
        return [(pred.iid, pred.est) for pred in top_n]

# Example usage:
# recommender = MovieRecommender('data/raw/ratings.csv', 'data/raw/movies.csv')
# recommender.train_model()
# recommendations = recommender.get_recommendations(user_id=1)
# print(recommendations)