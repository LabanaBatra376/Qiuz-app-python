from db import init_db, insert_question, fetch_random_questions, record_result, leaderboard

def play_quiz():
    username = input("Enter your name: ")
    questions = fetch_random_questions()
    score = 0
    for q in questions:
        print(f"\n{q[1]}")
        print(f"1. {q[2]}")
        print(f"2. {q[3]}")
        print(f"3. {q[4]}")
        print(f"4. {q[5]}")
        ans = int(input("Your answer (1-4): "))
        if ans == q[6]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer: {q[q[6]+1]}")
    print(f"\nFinal Score: {score}/{len(questions)}")
    record_result(username, score)

def add_question():
    question = input("Enter question: ")
    option1 = input("Option 1: ")
    option2 = input("Option 2: ")
    option3 = input("Option 3: ")
    option4 = input("Option 4: ")
    answer = int(input("Correct option (1-4): "))
    insert_question(question, option1, option2, option3, option4, answer)

def show_leaderboard():
    print("\n--- Leaderboard ---")
    for user, score in leaderboard():
        print(f"{user} - {score}")

def main():
    init_db()
    while True:
        print("\n1. Play Quiz")
        print("2. Add Question")
        print("3. Show Leaderboard")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            play_quiz()
        elif choice == "2":
            add_question()
        elif choice == "3":
            show_leaderboard()
        elif choice == "4":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
