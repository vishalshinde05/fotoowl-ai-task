import chromadb

# Connect to the database
client = chromadb.PersistentClient(path="data/chroma_db")

# Open the collection
collection = client.get_or_create_collection("video_styles")

# Search the database
results = collection.query(
    query_texts=["cinematic wedding"],
    n_results=1
)

# Print the result
print(results)