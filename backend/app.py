from flask import Flask, request, jsonify
import pickle
import pandas as pd
from flask_cors import CORS
from datetime import datetime

# import mongodb collection
from mongodb import search_collection

app = Flask(__name__)
CORS(app)

# load trained model
model = pickle.load(open("models/random_forest_rating.pkl", "rb"))

# load datasets
movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv", nrows=1000000)

# compute movie features
avg_ratings = ratings.groupby("movieId")["rating"].mean().reset_index()

rating_count = ratings.groupby("movieId")["rating"].count().reset_index()
rating_count.rename(columns={"rating": "rating_count"}, inplace=True)

movie_features = pd.merge(avg_ratings, rating_count, on="movieId")

data = pd.merge(movies, movie_features, on="movieId")

# dummy sentiment score used in training
sentiment_score = 0.5


@app.route("/")
def home():
    return "Movie Prediction API Running"


@app.route("/predict", methods=["POST"])
def predict():

    movie_title = request.json["title"]

    movie = data[data["title"].str.lower().str.contains(movie_title.lower(), na=False)]

    if movie.empty:
        return jsonify({"error": "Movie not found in dataset"})

    rating_count = movie["rating_count"].values[0]

    features = [[rating_count, sentiment_score]]

    predicted_rating = model.predict(features)[0]

    result = round(float(predicted_rating), 2)

    # SAVE SEARCH TO MONGODB
    search_collection.insert_one({
        "movie_title": movie_title,
        "predicted_rating": result,
        "timestamp": datetime.now()
    })

    return jsonify({
        "movie": movie_title,
        "predicted_rating": result
    })


@app.route("/movies", methods=["GET"])
def get_movies():

    movie_list = movies["title"].head(100).tolist()

    return jsonify(movie_list)

@app.route("/search-history", methods=["GET"])
def get_history():

    history = list(search_collection.find({}, {"_id": 0}))

    return jsonify(history)


if __name__ == "__main__":
    app.run(debug=True)