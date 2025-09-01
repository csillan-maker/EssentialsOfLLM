import os
import chromadb
from chromadb.utils import embedding_functions
import openai
import json

try:
    api_key = os.environ.get("OPENAI_API_KEY")
except:
    api_key = None
if not api_key:
    raise ValueError("Please set the OPENAI_API_KEY environment variable.")
print("Using OpenAI API key:", api_key)
openai_embedding = embedding_functions.OpenAIEmbeddingFunction( model_name = "text-embedding-3-small", api_key=api_key,)

chroma_client = chromadb.PersistentClient(path="C:\\Endava\\EndevLocal\\EssentialsofLLM\\chroma_db")
try:
    collection = chroma_client.get_collection(name="book_summaries", embedding_function=openai_embedding)
except:
    collection = chroma_client.create_collection(name="book_summaries", embedding_function=openai_embedding)

# openai embedding

def add_book_summary(title, summary):
    """Add a book summary to the collection."""
    print(f"Adding summary for '{title}' to the collection... summary: {summary}")

    collection.add(
        documents=[summary],
        metadatas=[{"title": title}],
        ids=[title],
    )
    print(f"Added summary for '{title}' to the collection.")

def query_book_summaries(p_query, n_results=5):
    """Query the collection for book summaries similar to the query."""
    l_results = collection.query(
        query_texts=[p_query],
        n_results=n_results
    )
    return l_results

def read_book_summaries_from_file(file_path):
    """Read book summaries from a json file and add them to the collection."""
    with open(file_path, 'r') as file:
        book_summaries = json.load(file)
        print(book_summaries)
        for book in book_summaries:
            title = book.get('title')
            summary = book.get('summary')
            if title is None or summary is None:
                print(f"Skipping book with missing title or summary: {book}")
                continue
            add_book_summary(title, summary)
            print(f"Processed summary for '{title}'.")

if __name__ == "__main__":
    # Example usage
    # read_book_summaries_from_file('C:\\Endava\\EndevLocal\\EssentialsofLLM\\book_summary.json')
    print("Book summaries added to the collection.")

    # Query the collection
    query = "What is the summary of 'The Great Gatsby'?"
    results = query_book_summaries(query)
    print(results)
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        print(f"📘 Title: {meta['title']}\n📄 Summary: {doc}\n")