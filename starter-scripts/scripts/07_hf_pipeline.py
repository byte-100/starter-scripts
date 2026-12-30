from transformers import pipeline

classifier = pipeline(
    task="sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
    revision="714eb0f",
    trust_remote_code=False,
)

results = classifier([
    "Finished my SQLite CRUD app and pushed it to GitHub!",
    "The database query failed due to a missing column.",
])

for item in results:
    print(item)