import pandas as pd
import pickle
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

print("Loading datasets...")

movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv", nrows=1000000)
reviews = pd.read_csv("data/IMDB Dataset.csv")

print("Datasets loaded")

# ----------------------------------
# Feature Engineering
# ----------------------------------

print("Processing ratings...")

# Average rating per movie
avg_ratings = ratings.groupby("movieId")["rating"].mean().reset_index()

# Number of ratings per movie
rating_count = ratings.groupby("movieId")["rating"].count().reset_index()
rating_count.rename(columns={"rating": "rating_count"}, inplace=True)

movie_features = pd.merge(avg_ratings, rating_count, on="movieId")

# Merge with movies dataset
data = pd.merge(movies, movie_features, on="movieId")

print("MovieLens features ready")

# ----------------------------------
# Sentiment Analysis
# ----------------------------------

print("Calculating sentiment scores...")

analyzer = SentimentIntensityAnalyzer()

reviews["sentiment_score"] = reviews["review"].apply(
    lambda x: analyzer.polarity_scores(str(x))["compound"]
)

avg_sentiment = reviews["sentiment_score"].mean()

data["sentiment_score"] = avg_sentiment

print("Sentiment features added")

# ----------------------------------
# Prepare Training Dataset
# ----------------------------------

X = data[["rating_count", "sentiment_score"]]
y = data["rating"]

print("Splitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ----------------------------------
# Train Model
# ----------------------------------

print("Training Random Forest model...")

model = RandomForestRegressor(n_estimators=100)

model.fit(X_train, y_train)

# ----------------------------------
# Evaluation
# ----------------------------------

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Model Evaluation")
print("MAE:", mae)
print("R2 Score:", r2)

# ----------------------------------
# Save Model
# ----------------------------------

with open("models/random_forest_rating.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved as models/random_forest_rating.pkl")