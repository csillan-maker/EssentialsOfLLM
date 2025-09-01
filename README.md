```markdown
# Book Recommendation Chatbot

A web application that provides book recommendations using FastAPI, OpenAI, and ChromaDB. Includes both a web form and a React frontend.

## Features

- Get book recommendations based on your query
- Choose the number of recommendations (1-5)
- Offensive language filtering
- Uses OpenAI for conversational responses
- Stores and queries book summaries with ChromaDB
- Web form and CLI interface
- React frontend (see `frontend/`)

## Requirements

- Python 3.8+
- Node.js (for React frontend)
- FastAPI
- Uvicorn
- OpenAI Python SDK
- ChromaDB

## Setup

1. **Clone the repository:**
   ```sh
   git clone <your-repo-url>
   cd <your-repo-directory>
   ```

2. **Install Python dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Set your OpenAI API key:**
   ```sh
   set OPENAI_API_KEY=your_openai_api_key
   ```

4. **Prepare the ChromaDB database:**
   - Ensure `book_summary.json` is present and paths in `embedding.py` and `tool.py` are correct.
   - Run:
     ```sh
     python embedding.py
     ```

5. **Run the FastAPI app:**
   ```sh
   uvicorn app:app --reload
   ```

6. **(Optional) Run the CLI:**
   ```sh
   python cli.py
   ```

7. **(Optional) Start the React frontend:**
   ```sh
   cd frontend
   npm install
   npm start
   ```

## Project Structure

- `app.py` — FastAPI backend
- `chatBot.py` — Book recommendation logic
- `embedding.py` — ChromaDB integration
- `tool.py` — Book summary utilities
- `cli.py` — Command-line interface
- `static/style.css` — Web form styling
- `frontend/` — React frontend
- `book_summary.json` — Book summaries data

## License

MIT License

```
Replace `<your-repo-url>` and `<your-repo-directory>` as needed.