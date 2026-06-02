print("============================")
print("   Welcome to Quiz Master   ")
print("============================")

name = input("\nEnter your name: ")

while not name.isalpha():
    print("Invalid name. Use letters only.")
    name = input("Enter your name: ")

print(f"✔ Welcome, {name.capitalize()}!")

print("\nSelect Difficulty Level:")
print("1. Easy (1 point per question)")
print("2. Medium (2 points per question)")
print("3. Hard (3 points per question)")
choice_1 = int(input("Choose (1-3): "))

# EASY QUESTIONS
easy_questions = [
    {
        "question": "What is 2 + 2?",
        "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
        "correct": "B"
    },
    {
        "question": "What is the color of the sky?",
        "options": ["A) Red", "B) Blue", "C) Green", "D) Yellow"],
        "correct": "B"
    },
    {
        "question": "How many legs does a dog have?",
        "options": ["A) 2", "B) 3", "C) 4", "D) 5"],
        "correct": "C"
    },
    {
        "question": "What is 10 / 2?",
        "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
        "correct": "C"
    },
    {
        "question": "Is ice cold?",
        "options": ["A) Yes", "B) No", "C) Maybe", "D) Sometimes"],
        "correct": "A"
    },
    {
        "question": "What is 5 * 2?",
        "options": ["A) 10", "B) 15", "C) 20", "D) 25"],
        "correct": "A"
    },
    {
        "question": "How many fingers do you have?",
        "options": ["A) 8", "B) 10", "C) 12", "D) 15"],
        "correct": "B"
    },
    {
        "question": "What is 3 + 3?",
        "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
        "correct": "B"
    },
    {
        "question": "What is the smallest number?",
        "options": ["A) 1", "B) 2", "C) 3", "D) 4"],
        "correct": "A"
    },
    {
        "question": "Is fire hot?",
        "options": ["A) Yes", "B) No", "C) Maybe", "D) Sometimes"],
        "correct": "A"
    }
]

# MEDIUM QUESTIONS
medium_questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A) London", "B) Paris", "C) Berlin", "D) Madrid"],
        "correct": "B"
    },
    {
        "question": "What is 15 * 4?",
        "options": ["A) 45", "B) 50", "C) 60", "D) 75"],
        "correct": "C"
    },
    {
        "question": "Which planet is closest to the Sun?",
        "options": ["A) Venus", "B) Earth", "C) Mercury", "D) Mars"],
        "correct": "C"
    },
    {
        "question": "What is 7 ** 2?",
        "options": ["A) 14", "B) 49", "C) 77", "D) 72"],
        "correct": "B"
    },
    {
        "question": "How many continents are there?",
        "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
        "correct": "C"
    },
    {
        "question": "What is the largest ocean?",
        "options": ["A) Atlantic", "B) Indian", "C) Arctic", "D) Pacific"],
        "correct": "D"
    },
    {
        "question": "What is 100 / 5?",
        "options": ["A) 15", "B) 20", "C) 25", "D) 30"],
        "correct": "B"
    },
    {
        "question": "Who wrote Romeo and Juliet?",
        "options": ["A) Jane Austen", "B) Mark Twain", "C) William Shakespeare", "D) Charles Dickens"],
        "correct": "C"
    },
    {
        "question": "What is 12 % 5?",
        "options": ["A) 1", "B) 2", "C) 3", "D) 4"],
        "correct": "B"
    },
    {
        "question": "What is the smallest prime number?",
        "options": ["A) 0", "B) 1", "C) 2", "D) 3"],
        "correct": "C"
    }
]

# HARD QUESTIONS
hard_questions = [
    {
        "question": "What is the derivative of x^3?",
        "options": ["A) 3x^2", "B) 3x", "C) x^2", "D) 2x^3"],
        "correct": "A"
    },
    {
        "question": "What is the chemical symbol for Gold?",
        "options": ["A) Go", "B) Gd", "C) Au", "D) Ag"],
        "correct": "C"
    },
    {
        "question": "Who wrote 1984?",
        "options": ["A) George Orwell", "B) Aldous Huxley", "C) Ray Bradbury", "D) Philip K. Dick"],
        "correct": "A"
    },
    {
        "question": "What is 256 ** 0.5?",
        "options": ["A) 8", "B) 12", "C) 16", "D) 20"],
        "correct": "C"
    },
    {
        "question": "What is the capital of Kazakhstan?",
        "options": ["A) Almaty", "B) Astana", "C) Aktobe", "D) Atyrau"],
        "correct": "B"
    },
    {
        "question": "What is the atomic number of Carbon?",
        "options": ["A) 4", "B) 5", "C) 6", "D) 7"],
        "correct": "C"
    },
    {
        "question": "What is the speed of light?",
        "options": ["A) 3 × 10^8 m/s", "B) 3 × 10^7 m/s", "C) 3 × 10^9 m/s", "D) 3 × 10^6 m/s"],
        "correct": "A"
    },
    {
        "question": "Who composed Beethoven's 9th Symphony?",
        "options": ["A) Mozart", "B) Beethoven", "C) Bach", "D) Chopin"],
        "correct": "B"
    },
    {
        "question": "What is the square root of 729?",
        "options": ["A) 25", "B) 26", "C) 27", "D) 28"],
        "correct": "C"
    },
    {
        "question": "What year did World War II end?",
        "options": ["A) 1943", "B) 1944", "C) 1945", "D) 1946"],
        "correct": "C"
    }
]

# SELECT QUESTIONS BASED ON DIFFICULTY
if choice_1 == 1:
    selected_questions = easy_questions
    points_per_question = 1
    difficulty_name = "Easy"
elif choice_1 == 2:
    selected_questions = medium_questions
    points_per_question = 2
    difficulty_name = "Medium"
elif choice_1 == 3:
    selected_questions = hard_questions
    points_per_question = 3
    difficulty_name = "Hard"
else:
    print("Invalid choice. Defaulting to Easy.")
    selected_questions = easy_questions
    points_per_question = 1
    difficulty_name = "Easy"

# LEADERBOARD - PRE-FILLED DATA
leaderboard = [
    {"name": "Alice", "score": 28, "max_score": 30, "grade": "A", "difficulty": "Hard"},
    {"name": "Bob", "score": 18, "max_score": 30, "grade": "C", "difficulty": "Easy"},
    {"name": "Sarah", "score": 26, "max_score": 20, "grade": "A+", "difficulty": "Medium"},
    {"name": "Mike", "score": 20, "max_score": 30, "grade": "B", "difficulty": "Hard"}
]

# PLAYER STATS STORAGE
player_stats = []

while True:
    print("\nMain Menu")
    print("---------")
    print("1. Start Quiz")
    print("2. View Leaderboard")
    print("3. My Stats")
    print("4. Exit")

    choice_2 = int(input("Choose (1-4): "))

    if choice_2 == 1:
        score = 0
        correct_count = 0
        streak = 0
        longest_streak = 0
        total_bonus = 0
        
        print("\nStarting Quiz...")
        print(f"You will answer 10 questions. Each correct answer: +{points_per_question} points.\n")

        for question_num in range(10):
            current_question = selected_questions[question_num]
            
            print("============================")
            print(f"Question {question_num + 1} of 10")
            print("============================\n")
            
            print(current_question["question"])
            print()
            
            for option in current_question["options"]:
                print(option)
            
            # INPUT VALIDATION
            valid_answer = False
            while not valid_answer:
                answer = input("\nYour answer: ").upper()
                
                if answer not in ["A", "B", "C", "D"]:
                    print("Invalid input. Use A, B, C, or D.")
                else:
                    valid_answer = True
            
            # CHECK ANSWER
            if answer == current_question["correct"]:
                print("✔ Correct!")
                score += points_per_question
                correct_count += 1
                streak += 1
                
                # BONUS POINTS FOR STREAK
                if streak == 3:
                    bonus = pow(2, streak - 2) * points_per_question
                    total_bonus += bonus
                    score += bonus
                    print(f"Points: +{points_per_question}")
                    print(f"Your Score: {score}/{10 * points_per_question}")
                    print(f"Streak: {streak}")
                    print(f"🔥 {streak} Correct in a Row!")
                    print(f"Bonus Points: +{bonus}")
                    print(f"Your Score: {score}/{10 * points_per_question}")
                elif streak >= 4:
                    bonus = pow(2, streak - 2) * points_per_question
                    total_bonus += bonus
                    score += bonus
                    print(f"Points: +{points_per_question}")
                    print(f"Your Score: {score}/{10 * points_per_question}")
                    print(f"Streak: {streak}")
                else:
                    print(f"Points: +{points_per_question}")
                    print(f"Your Score: {score}/{10 * points_per_question}")
                    print(f"Streak: {streak}")
            else:
                print(f"✗ Wrong! The answer was {current_question['correct']}.")
                print(f"Your Score: {score}/{10 * points_per_question}")
                streak = 0
                print(f"Streak: {streak}")
            
            # Track longest streak
            if streak > longest_streak:
                longest_streak = streak
            
            print("\n---\n")

        max_score = 10 * points_per_question
        percentage = round((correct_count / 10) * 100, 2)
        
        # Grade assignment
        if percentage >= 90:
            grade = "A+"
        elif percentage >= 85:
            grade = "A"
        elif percentage >= 80:
            grade = "B"
        elif percentage >= 70:
            grade = "C"
        else:
            grade = "F"

        print("============================")
        print("     Quiz Complete!")
        print("============================")
        print(f"Name              : {name.capitalize()}")
        print(f"Score             : {score} / {max_score}")
        print(f"Percentage        : {percentage}%")
        print(f"Grade             : {grade}")
        print(f"Longest Streak    : {longest_streak}")
        print(f"Difficulty        : {difficulty_name}")
        print("============================")

        # Add to leaderboard
        leaderboard.append({
            "name": name.capitalize(),
            "score": score,
            "max_score": max_score,
            "grade": grade,
            "difficulty": difficulty_name
        })

        # Add to player stats
        player_stats.append({
            "score": score,
            "max_score": max_score,
            "grade": grade,
            "difficulty": difficulty_name,
            "longest_streak": longest_streak
        })

    elif choice_2 == 2:
        print("\nLeaderboard - All Quizzes")
        print("==========================")
        print(f"{'Rank':<6} {'Name':<14} {'Score':<8} {'Grade':<8} {'Difficulty':<12}")
        print("-"*50)
        
        sorted_leaderboard = sorted(leaderboard, key=lambda x: x["score"], reverse=True)
        
        for rank, entry in enumerate(sorted_leaderboard, 1):
            score_display = f"{entry['score']}/{entry['max_score']}"
            print(f"{rank:<6} {entry['name']:<14} {score_display:<8} {entry['grade']:<8} {entry['difficulty']:<12}")

    elif choice_2 == 3:
        if len(player_stats) == 0:
            print("\nNo quiz attempts yet!")
        else:
            total_score = sum(s["score"] for s in player_stats)
            total_max = sum(s["max_score"] for s in player_stats)
            avg_score = round(total_score / len(player_stats), 2)
            accuracy = round((sum(s["score"] / s["max_score"] * 100 for s in player_stats) / len(player_stats)), 2)
            max_streak = max(s["longest_streak"] for s in player_stats)
            
            print("\nLifetime Statistics")
            print("===================")
            print(f"Name                      : {name.capitalize()}")
            print(f"Total Quizzes Played      : {len(player_stats)}")
            print(f"Average Score             : {avg_score}/{round(total_max / len(player_stats), 2)}")
            print(f"Highest Score             : {max(s['score'] for s in player_stats)}/{max(s['max_score'] for s in player_stats)}")
            print(f"Lowest Score              : {min(s['score'] for s in player_stats)}/{min(s['max_score'] for s in player_stats)}")
            print(f"Best Grade                : {max(s['grade'] for s in player_stats)}")
            print(f"Overall Accuracy          : {accuracy}%")
            print(f"Longest Streak (Overall)  : {max_streak}")
            print(f"Total Questions Answered  : {len(player_stats) * 10}")
            print(f"Most Common Difficulty    : {max(set(s['difficulty'] for s in player_stats), key=list(s['difficulty'] for s in player_stats).count)}")

    elif choice_2 == 4:
        print("\n============================")
        print("     Thanks for Playing!")
        print("============================\n")
        
        if len(player_stats) > 0:
            total_score = sum(s["score"] for s in player_stats)
            total_max = sum(s["max_score"] for s in player_stats)
            accuracy = round((total_score / total_max) * 100, 2)
            max_score_val = max(s["score"] for s in player_stats)
            max_streak = max(s["longest_streak"] for s in player_stats)
            
            print("Final Summary:")
            print(f"- Name: {name.capitalize()}")
            print(f"- Total Quizzes: {len(player_stats)}")
            print(f"- Average Score: {round(total_score / len(player_stats), 2)}/{round(total_max / len(player_stats), 2)}")
            print(f"- Best Score: {max_score_val}/{max(s['max_score'] for s in player_stats)}")
            print(f"- Accuracy: {accuracy}%")
            print(f"- Longest Streak: {max_streak}\n")
        
        print("             See you soon!")
        print("============================\n")
        break

    else:
        print("Invalid choice. Try again.")