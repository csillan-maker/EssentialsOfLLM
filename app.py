from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from chatBot import get_book_recommendation

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
def get_home_form():
    return """
    <html>
        <head>
            <title>Book Recommendation Chatbot</title>
            <link rel="stylesheet" href="/static/style.css">
        </head>
        <body>
            <div class="container">
                <h2>Book Recommendation Chatbot</h2>
                <form action="/recommend_form" method="post">
                    <label for="user_query">Your question:</label>
                    <input type="text" id="user_query" name="user_query" required>
                    <label for="max_n">Number of recommendations:</label>
                    <input type="number" id="max_n" name="max_n" value="2" min="1" max="5">
                    <button type="submit">Ask</button>
                </form>
            </div>
        </body>
    </html>
    """

@app.post("/recommend_form", response_class=HTMLResponse)
async def recommend_form(user_query: str = Form(...), max_n: int = Form(2)):
    result = get_book_recommendation(user_query, max_n)
    return f"""
    <html>
        <head>
            <title>Book Recommendation Result</title>
            <link rel="stylesheet" href="/static/style.css">
        </head>
        <body>
            <div class="container">
                <h2>Book Recommendation Chatbot</h2>
                <p><b>Your question:</b> {user_query}</p>
                <div class="result">
                    <p><b>Recommendations:</b> {result}</p>
                </div>
                <form action="/recommend_form" method="post">
                    <label for="user_query">Your question:</label>
                    <input type="text" id="user_query" name="user_query" required>
                    <label for="max_n">Number of recommendations:</label>
                    <input type="number" id="max_n" name="max_n" value="{max_n}" min="1" max="5">
                    <button type="submit">Ask</button>
                </form>
            </div>
        </body>
    </html>
    """