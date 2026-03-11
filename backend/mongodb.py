from pymongo import MongoClient

# connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# database
db = client["movie_db"]

# collections
movies_collection = db["movies"]
ratings_collection = db["ratings"]
tags_collection = db["tags"]
reviews_collection = db["reviews"]

# NEW COLLECTION FOR SEARCH HISTORY
search_collection = db["search_history"]