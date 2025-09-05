import sqlite3

def init_db():
    conn = sqlite3.connect("quiz.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS questions
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  question TEXT,
                  option1 TEXT,
                  option2 TEXT,
                  option3 TEXT,
                  option4 TEXT,
                  answer INTEGER)''')
    c.execute('''CREATE TABLE IF NOT EXISTS results
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  username TEXT,
                  score INTEGER)''')
    conn.commit()
    conn.close()

def insert_question(question, option1, option2, option3, option4, answer):
    conn = sqlite3.connect("quiz.db")
    c = conn.cursor()
    c.execute("INSERT INTO questions (question, option1, option2, option3, option4, answer) VALUES (?, ?, ?, ?, ?, ?)",
              (question, option1, option2, option3, option4, answer))
    conn.commit()
    conn.close()

def fetch_random_questions(limit=10):
    conn = sqlite3.connect("quiz.db")
    c = conn.cursor()
    c.execute("SELECT * FROM questions ORDER BY RANDOM() LIMIT ?", (limit,))
    rows = c.fetchall()
    conn.close()
    return rows

def record_result(username, score):
    conn = sqlite3.connect("quiz.db")
    c = conn.cursor()
    c.execute("INSERT INTO results (username, score) VALUES (?, ?)", (username, score))
    conn.commit()
    conn.close()

def leaderboard():
    conn = sqlite3.connect("quiz.db")
    c = conn.cursor()
    c.execute("SELECT username, score FROM results ORDER BY score DESC LIMIT 5")
    rows = c.fetchall()
    conn.close()
    return rows
