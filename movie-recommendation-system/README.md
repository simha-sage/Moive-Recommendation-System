# AI/ML Project: Movie Recommendation System

## Overview
This project implements a **Movie Recommendation System** using **Collaborative Filtering** techniques, specifically **Singular Value Decomposition (SVD)**, to predict user ratings for unseen movies. The system is built from scratch using the MovieLens dataset.

## Dataset
The project utilizes the MovieLens dataset, which consists of two main files:
- **ratings.csv**: Contains user ratings for movies, structured with user IDs, movie IDs, and rating values.
- **movies.csv**: Contains metadata about movies, including movie IDs, titles, genres, and other attributes.

## Model Methodology
The recommendation system employs **Collaborative Filtering** through the **SVD** algorithm, which decomposes the user-item interaction matrix into latent factors representing user preferences and item characteristics. This allows the model to predict ratings for movies that users have not yet rated.

## Evaluation Metric
The model's performance is evaluated using **Root Mean Square Error (RMSE)**, which measures the differences between predicted and actual ratings. A lower RMSE indicates better predictive accuracy.

## Example Results
The model aims to achieve a predictive accuracy (RMSE) around **0.92** or better. The console output will display the RMSE score and sample predicted ratings for users.

## How to Run the Project
1. Clone the repository:
   ```
   git clone <repository-url>
   cd movie-recommendation-system
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the main script to load data, train the model, and output recommendations:
   ```
   python main.py
   ```

4. (Optional) Launch the Streamlit app for an interactive interface:
   ```
   streamlit run app/app.py
   ```

## Project Structure
```
movie-recommendation-system/
├── data/
│   ├── raw/
│   │   ├── ratings.csv
│   │   └── movies.csv
│   └── processed/
├── src/
│   ├── __init__.py
│   ├── load_data.py
│   ├── preprocess.py
│   ├── model.py
│   ├── evaluate.py
│   ├── recommend.py
│   └── utils.py
├── notebooks/
│   └── exploratory_analysis.ipynb
├── app/
│   └── app.py
├── tests/
│   └── test_pipeline.py
├── requirements.txt
├── main.py
└── README.md
```