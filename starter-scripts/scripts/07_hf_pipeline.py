from transformers import pipeline

classifier = pipeline("sentiment-analysis")
results = classifier([
    "Finished my SQLite CRUD app and pushed it to GitHub!",
    "The database query failed due to a missing column."
])

for item in results:
    print(item)