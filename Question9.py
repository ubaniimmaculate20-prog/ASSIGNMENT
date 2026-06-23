def run_quiz(selected_level):
    # Complete list of 15 questions stored as tuples (Question, Answer, Difficulty, Points)
    quiz_bank = [
        # Easy Questions (2 Points each)
        ("What is the keyword to define a function in Python?", "def", "Easy", 2),
        ("Which data type stores True or False values?", "boolean", "Easy", 2),
        ("What symbol is used to start a comment in Python?", "#", "Easy", 2),
        ("What function prints output to the console?", "print", "Easy", 2),
        ("Is Python an object-oriented language? (yes/no)", "yes", "Easy", 2),
        
        # Medium Questions (5 Points each)
        ("What method adds an item to the end of a list?", "append", "Medium", 5),
        ("Which keyword is used to handle exceptions along with 'try'?", "except", "Medium", 5),
        ("What data structure uses key-value pairs?", "dictionary", "Medium", 5),
        ("Which operator finds the remainder of a division?", "%", "Medium", 5),
        ("How do you get the total number of items in a list? (name of function)", "len", "Medium", 5),
        
        # Hard Questions (10 Points each)
        ("What keyword returns a generator instead of a value in a function?", "yield", "Hard", 10),
        ("What is the output of bool([]) in Python? (True/False)", "False", "Hard", 10),
        ("Are Python tuples mutable? (yes/no)", "no", "Hard", 10),
        ("What method removes all whitespace from the beginning and end of a string?", "strip", "Hard", 10),
        ("What special method is called when an object is initialized?", "__init__", "Hard", 10)
    ]
    
    print(f"\n=== Starting Quiz: {selected_level} Level ===")
    
    filtered_questions = []
    max_possible_score = 0
    
    # Filter questions using a loop
    for q in quiz_bank:
        if q[2].lower() == selected_level.lower():
            filtered_questions.append(q)
            max_possible_score += q[3]
            
    if not filtered_questions:
        print("Invalid difficulty level selected.")
        return

    user_score = 0
    questions_asked = 0
    
    for question, answer, difficulty, points in filtered_questions:
        questions_asked += 1
        print(f"\nQuestion {questions_asked}: {question}")
        user_ans = input("Your Answer: ").strip().lower()
        
        if user_ans == answer.lower():
            print(f"Correct! +{points} points.")
            user_score += points
        else:
            print(f"Wrong. The correct answer was: {answer}")
            
    # Calculate performance percentages
    percentage = (user_score / max_possible_score) * 100
    
    print("\n" + "="*30)
    print("=== QUIZ RESULTS ===")
    print("="*30)
    print(f"Total Score: {user_score} / {max_possible_score} points")
    print(f"Percentage: {percentage:.1f}%")
    
    # Conditional performance messages
    if percentage == 100:
        print("Remark: Flawless victory! You are a Python Master.")
    elif percentage >= 75:
        print("Remark: Excellent job! You really know your stuff.")
    elif percentage >= 50:
        print("Remark: Good effort! Passable, but room to brush up.")
    else:
        print("Remark: Keep studying! Python takes time and practice to master.")

# --- Main Program Testing ---
if __name__ == "__main__":
    # You can change the input string to "Easy", "Medium", or "Hard" to test different tiers
    # Since this is interactive, it will prompt you for answers in your terminal!
    chosen_level = "Easy" 
    run_quiz(chosen_level)