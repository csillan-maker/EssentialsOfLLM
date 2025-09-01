# chatbot.py
import openai
from embedding import query_book_summaries
import os
from openai import OpenAI
from tool import get_summary_by_title

api_key = os.environ.get("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)
offensive_words = {"badword1", "badword2", "offensiveword"}

def contains_offensive_language(text):
    text_lower = text.lower()
    return any(word in text_lower for word in offensive_words)


def get_book_recommendation(user_query, max_n=2) -> str:
    # Query vector store for relevant books
    if contains_offensive_language(user_query):
        return "I'm sorry, but I cannot process requests with offensive language."
    results = query_book_summaries(user_query, n_results=max_n)
    if not results["documents"][0]:
        return "Sorry, I couldn't find a suitable book recommendation."
    print(results["metadatas"][0])
    book_titles = [result["title"] for result in results["metadatas"][0]]
    book_summaries = [get_summary_by_title(title) for title in book_titles]

    # Use GPT to generate a conversational response
    prompt = (
        f"A user asked: '{user_query}'\n"
        f"The recommended book/books are the following titles with summaries:\n"
    )
    for book_titles, book_summary in zip(book_titles, book_summaries):
        prompt += (
            f"Title: {book_titles}\n"
            f"Summary: {book_summary}\n\n"
        )
    prompt += f"Respond conversationally and explain why this book/books is/are a good fit."

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful book recommendation assistant."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content.strip()