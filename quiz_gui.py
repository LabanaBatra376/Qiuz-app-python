import tkinter as tk
from tkinter import messagebox
from db import init_db, fetch_random_questions, record_result

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz App")
        self.root.geometry("500x400")  # Set window size
        self.root.config(bg="#f0f4f7")  # Soft background color
        self.username = None
        self.score = 0
        self.q_index = 0
        self.questions = []
        self.start_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def start_screen(self):
        self.clear_screen()

        frame = tk.Frame(self.root, bg="#f0f4f7")
        frame.pack(expand=True)

        tk.Label(frame, text="Welcome to the Quiz!", font=("Arial", 18, "bold"), bg="#f0f4f7", fg="#333").pack(pady=20)
        tk.Label(frame, text="Enter your name:", font=("Arial", 12), bg="#f0f4f7").pack(pady=10)

        self.name_entry = tk.Entry(frame, font=("Arial", 12), width=25, bd=2, relief="solid")
        self.name_entry.pack(pady=5)

        tk.Button(frame, text="Start Quiz", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                  activebackground="#45a049", width=15, command=self.start_quiz).pack(pady=20)

    def start_quiz(self):
        self.username = self.name_entry.get()
        if not self.username.strip():
            messagebox.showwarning("Input Error", "Please enter your name!")
            return
        self.questions = fetch_random_questions(10)
        self.q_index = 0
        self.score = 0
        self.show_question()

    def show_question(self):
        self.clear_screen()

        if self.q_index < len(self.questions):
            q = self.questions[self.q_index]
            frame = tk.Frame(self.root, bg="#f0f4f7")
            frame.pack(expand=True, fill="both")

            tk.Label(frame, text=f"Question {self.q_index + 1}", font=("Arial", 14, "bold"), bg="#f0f4f7", fg="#444").pack(pady=10)
            tk.Label(frame, text=q[1], wraplength=450, font=("Arial", 13), bg="#f0f4f7").pack(pady=20)

            options = [q[2], q[3], q[4], q[5]]
            for i, opt in enumerate(options, 1):
                tk.Button(frame, text=opt, font=("Arial", 12), width=40, height=1,
                          bg="#2196F3", fg="white", activebackground="#1976D2",
                          command=lambda i=i: self.check_answer(i)).pack(pady=5)
        else:
            self.end_quiz()

    def check_answer(self, ans):
        correct_ans = self.questions[self.q_index][6]
        if ans == correct_ans:
            self.score += 1
            messagebox.showinfo("Result", "✅ Correct!")
        else:
            correct_text = self.questions[self.q_index][correct_ans+1]
            messagebox.showinfo("Result", f"❌ Wrong!\nCorrect answer: {correct_text}")
        self.q_index += 1
        self.show_question()

   
    def end_quiz(self):
        record_result(self.username, self.score)

        # Create a new window for final score
        result_window = tk.Toplevel(self.root)
        result_window.title("Quiz Result")
        result_window.geometry("420x300")
        result_window.config(bg="#f0f4f7")

        # Make window focused on top
        result_window.transient(self.root)
        result_window.grab_set()

        frame = tk.Frame(result_window, bg="#f0f4f7")
        frame.pack(expand=True, fill="both")

        # Final result labels
        tk.Label(frame, text="🎉 Quiz Over! 🎉",
                 font=("Arial", 16, "bold"), bg="#f0f4f7", fg="#333").pack(pady=15)

        tk.Label(frame, text=f"Well done, {self.username}!",
                 font=("Arial", 14), bg="#f0f4f7").pack(pady=5)

        tk.Label(frame, text=f"🏆 Final Score: {self.score}/{len(self.questions)}",
                 font=("Arial", 14, "bold"), bg="#f0f4f7", fg="#4CAF50").pack(pady=10)

        # Buttons
        tk.Button(frame, text="🔄 Play Again", font=("Arial", 12, "bold"),
                  bg="#4CAF50", fg="white", activebackground="#45a049",
                  width=15, command=lambda: [result_window.destroy(), self.start_screen()]
                  ).pack(pady=8)

        tk.Button(frame, text="🏆 Show Leaderboard", font=("Arial", 12, "bold"),
                  bg="#2196F3", fg="white", activebackground="#1976D2",
                  width=18, command=self.show_leaderboard
                  ).pack(pady=8)

        tk.Button(frame, text="❌ Exit", font=("Arial", 12, "bold"),
                  bg="#f44336", fg="white", activebackground="#d32f2f",
                  width=10, command=self.root.quit
                  ).pack(pady=8)


    def show_leaderboard(self):
        # Fetch results from DB
        from db import leaderboard  # make sure your db.py has this function

        leaderboard_window = tk.Toplevel(self.root)
        leaderboard_window.title("Leaderboard")
        leaderboard_window.geometry("400x300")
        leaderboard_window.config(bg="#f0f4f7")

        leaderboard_window.transient(self.root)
        leaderboard_window.grab_set()

        frame = tk.Frame(leaderboard_window, bg="#f0f4f7")
        frame.pack(expand=True, fill="both", padx=10, pady=10)

        tk.Label(frame, text="🏆 Leaderboard 🏆", 
                 font=("Arial", 16, "bold"), bg="#f0f4f7", fg="#333").pack(pady=10)

        results = leaderboard()  # returns list of (username, score)
        if not results:
            tk.Label(frame, text="No records yet.", font=("Arial", 12), bg="#f0f4f7").pack(pady=20)
        else:
            for i, (user, score) in enumerate(results, start=1):
                tk.Label(frame, text=f"{i}. {user} — {score}", 
                         font=("Arial", 12), bg="#f0f4f7").pack(anchor="w", padx=20)

          


if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
