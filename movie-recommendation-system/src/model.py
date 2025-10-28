from surprise import SVD, Dataset, Reader
from surprise.model_selection import train_test_split
from surprise import accuracy
import pandas as pd

class MovieRecommendationModel:
    def __init__(self, ratings_file):
        self.ratings_file = ratings_file
        self.model = None
        self.trainset = None

    def load_data(self):
        reader = Reader(line_format='user item rating', sep=',')
        data = Dataset.load_from_file(self.ratings_file, reader=reader)
        return data

    def train(self):
        data = self.load_data()
        self.trainset, _ = train_test_split(data, test_size=0.2)
        self.model = SVD()
        self.model.fit(self.trainset)

    def predict_rating(self, user_id, movie_id):
        return self.model.predict(user_id, movie_id).est

    def get_top_n_recommendations(self, user_id, n=10):
        # Get a list of all movie ids
        all_movie_ids = self.trainset.all_items()
        predictions = []

        for movie_id in all_movie_ids:
            pred = self.predict_rating(user_id, movie_id)
            predictions.append((movie_id, pred))

        # Sort predictions by estimated rating
        predictions.sort(key=lambda x: x[1], reverse=True)
        return predictions[:n]