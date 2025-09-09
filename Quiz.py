# Quiz Application

# Questions stored as a list of dictionaries
quiz = [
    {
        "question": "Which language is known as the backbone of web development?",
        "options": ["A. Python", "B. Java", "C. JavaScript", "D. C++"],
        "answer": "C"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["A. Central Processing Unit", "B. Computer Personal Unit", "C. Control Program Utility", "D. Central Program Unit"],
        "answer": "A"
    },
    {
        "question": "Which data structure uses FIFO (First In First Out)?",
        "options": ["A. Stack", "B. Queue", "C. Linked List", "D. Tree"],
        "answer": "B"
    },
    {
        "question": "Which company developed the Python language?",
        "options": ["A. Google", "B. Microsoft", "C. Python Software Foundation", "D. Apple"],
        "answer": "C"
    },
    {
        "question": "What is the value of 2 ** 3 in Python?",
        "options": ["A. 6", "B. 8", "C. 9", "D. 12"],
        "answer": "B"
    }
]

def run_quiz(quiz):
    score = 0
    print("=== Welcome to the Quiz Game ===\n")
    
    for i, q in enumerate(quiz, start=1):
        print(f"Q{i}: {q['question']}")
        for option in q['options']:
            print(option)
        
        answer = input("Your answer (A/B/C/D): ").upper()
        
        if answer == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer is {q['answer']}\n")
    
    print("=== Quiz Completed! ===")
    print(f"Your Score: {score}/{len(quiz)}")
    percentage = (score / len(quiz)) * 100
    print(f"Percentage: {percentage:.2f}%")
    
    if percentage == 100:
        print("Excellent! Perfect score!")
    elif percentage >= 60:
        print("Good job! You passed.")
    else:
        print("Better luck next time.")

# Run the quiz
if __name__ == "__main__":
    run_quiz(quiz)
