import random
from db import init_db, insert_question

sample_questions = [
    ("What is the capital of France?", "Paris", "London", "Berlin", "Madrid", 1),
    ("Which planet is known as the Red Planet?", "Earth", "Mars", "Jupiter", "Venus", 2),
    ("Who developed the theory of relativity?", "Newton", "Einstein", "Tesla", "Edison", 2),
    ("What is 5+7?", "10", "11", "12", "13", 3),
    ("Which language is this quiz app written in?", "C++", "Python", "Java", "Ruby", 2),
    ("What is the boiling point of water?", "90°C", "95°C", "100°C", "110°C", 3),
    ("Who is known as the father of computers?", "Charles Babbage", "Alan Turing", "Bill Gates", "Steve Jobs", 1),
    ("Which gas do humans need to breathe?", "Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen", 1),
    ("Which is the largest ocean on Earth?", "Atlantic", "Indian", "Pacific", "Arctic", 3),
    ("How many continents are there?", "5", "6", "7", "8", 3),
    ("What is 12 × 8?", "96", "108", "86", "92", 1),
    ("Which organ pumps blood in the body?", "Lungs", "Heart", "Kidneys", "Liver", 2),
    ("What is H2O?", "Hydrogen Peroxide", "Water", "Oxygen", "Helium", 2),
    ("Which country invented pizza?", "France", "USA", "Italy", "Greece", 3),
    ("Who painted the Mona Lisa?", "Van Gogh", "Leonardo da Vinci", "Picasso", "Michelangelo", 2),
    ("What is the capital of Japan?", "Seoul", "Beijing", "Tokyo", "Bangkok", 3),
    ("Which is the smallest prime number?", "0", "1", "2", "3", 3),
    ("What is 9²?", "81", "72", "99", "90", 1),
    ("Which planet has rings?", "Mars", "Venus", "Saturn", "Earth", 3),
    ("Which is the fastest land animal?", "Cheetah", "Tiger", "Horse", "Leopard", 1),
    ("Which blood group is universal donor?", "O-", "O+", "AB+", "A-", 1),
    ("What is the national animal of India?", "Tiger", "Lion", "Elephant", "Peacock", 1),
    ("Which instrument measures earthquakes?", "Thermometer", "Barometer", "Seismograph", "Hygrometer", 3),
    ("What is 15 ÷ 3?", "4", "5", "6", "7", 2),
    ("Which metal is liquid at room temperature?", "Mercury", "Iron", "Gold", "Aluminum", 1),
    ("What is the capital of Australia?", "Sydney", "Canberra", "Melbourne", "Perth", 2),
    ("Who wrote ‘Romeo and Juliet’?", "Shakespeare", "Dickens", "Homer", "Milton", 1),
    ("Which is the largest mammal?", "Elephant", "Blue Whale", "Giraffe", "Hippopotamus", 2),
    ("What is 1000 ÷ 10?", "10", "100", "1000", "110", 2),
    ("Which is the hottest planet?", "Venus", "Mercury", "Mars", "Jupiter", 1),
]

def seed():
    init_db()
    selected = random.sample(sample_questions, 10)  # pick 10 random questions
    for q in selected:
        insert_question(*q)

if __name__ == "__main__":
    seed()
    print("Database seeded with 10 random questions from the list!")
