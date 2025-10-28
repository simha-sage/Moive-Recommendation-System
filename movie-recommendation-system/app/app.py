import streamlit as st
from src.load_data import load_ratings, load_movies
from src.model import train_model, get_recommendations

def main():
    st.title("Movie Recommendation System")
    
    st.header("Get Movie Recommendations")
    
    # Load data
    ratings = load_ratings()
    movies = load_movies()
    
    # Train the model
    model = train_model(ratings)
    
    # User input for movie recommendations
    user_id = st.number_input("Enter your User ID:", min_value=1, step=1)
    num_recommendations = st.number_input("Number of recommendations:", min_value=1, max_value=20, value=5)
    
    if st.button("Get Recommendations"):
        recommendations = get_recommendations(model, user_id, movies, num_recommendations)
        st.write("Recommended Movies:")
        for movie in recommendations:
            st.write(movie)

if __name__ == "__main__":
    main()