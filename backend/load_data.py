import pandas as pd
from mongodb import movies_collection, ratings_collection, tags_collection, reviews_collection

print("Loading movies...")
movies = pd.read_csv("data/movies.csv")
movies_collection.insert_many(movies.to_dict("records"))
print("Movies inserted")

print("Loading tags...")
tags = pd.read_csv("data/tags.csv")
tags_collection.insert_many(tags.to_dict("records"))
print("Tags inserted")

print("Loading reviews...")
reviews = pd.read_csv("data/IMDB Dataset.csv")
reviews_collection.insert_many(reviews.to_dict("records"))
print("Reviews inserted")

print("Loading ratings in batches...")

chunk_size = 50000

for chunk in pd.read_csv("data/ratings.csv", chunksize=chunk_size):
    ratings_collection.insert_many(chunk.to_dict("records"))
    print("Inserted 50k ratings")

print("All data successfully loaded into MongoDB")