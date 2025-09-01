import json

def load_book_summaries() -> dict:
    """Loads book summaries from a predefined source.
    Loaded from book_summary.json for simplicity."""

    with open('C:\\Endava\\EndevLocal\\EssentialsofLLM\\book_summary.json', 'r') as file:
        book_summaries = json.load(file)
    return {book['title']: book['summary'] for book in book_summaries}


def get_summary_by_title(title: str) -> str:
    """Returns the full summary for the exact book title."""
    return book_summaries_dict.get(title, "Summary not found for this title.")


# Schema for OpenAI function calling
get_summary_by_title_schema = {
    "name": "get_summary_by_title",
    "description": "Returns the full summary for an exact book title.",
    "parameters": {
        "type": "object",
        "properties": {
            "title": {
                "type": "string",
                "description": "The exact title of the book"
            }
        },
        "required": ["title"]
    }
}

book_summaries_dict = load_book_summaries()