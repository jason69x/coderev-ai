import chromadb

client = chromadb.Client()
collection = client.create_collection("sentences")

sentences = [    "how to reverse a linked list",
    "binary search implementation",
    "merge two sorted arrays",
    "detect cycle in graph",
    "fibonacci using recursion",
    "best pizza recipe",
    "how to grow tomatoes",
    "dynamic programming knapsack problem",
    "implement quick sort algorithm",
    "breadth first search traversal",
    "hash table collision resolution",
    "operating system process scheduling",
    "SQL join types explained",
    "REST API design principles",
    "docker container basics",
    "morning yoga routine",
    "best travel destinations in europe",
    "how to brew pour over coffee",
    "interior design tips for small apartments",
    "history of jazz music",
    "cooking pasta carbonara",
    "gardening for beginners",
]

collection.add(
    documents=sentences,
    ids=[f"id_{i}" for i in range(len(sentences))]
)

results = collection.query(
    query_texts=["dynamic programming with list"],
    n_results=3,
)

print(results['documents'])
print(results['distances'])