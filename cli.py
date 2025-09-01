from chatBot import get_book_recommendation

def main():
    print("Welcome to the Book Recommendation Chatbot! (type 'exit' to quit)")
    while True:
        user_query = input("You: ")
        max_n = input("How many recommendations would you like? (default 2): ")
        if not max_n.isdigit():
            max_n = 2
        else:
            max_n = int(max_n)
            if max_n <= 0:
                max_n = 2
        if user_query.lower() == "exit":
            break
        answer = get_book_recommendation(user_query, max_n)
        print(f"Bot: {answer}\n")

if __name__ == "__main__":
    main()