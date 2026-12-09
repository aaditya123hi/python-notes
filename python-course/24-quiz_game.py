# python quiz game

questions = ("What is the capital of France?",
                    "What is 2 + 2?",
                    "What is the largest planet in our solar system?",
                    "Who wrote 'Romeo and Juliet'?")

options = (("A. Paris", "B. London", "C. Berlin", "D. Madrid"),
                    ("A. 3", "B. 4", "C. 5", "D. 6"),
                    ("A. Earth", "B. Mars", "C. Jupiter", "D. Saturn"),
                    ("A. William Shakespeare", "B. Charles Dickens", "C. Mark Twain", "D. Jane Austen"))

answers = ("A", "B", "C", "A")
guess = []
Score = 0
questions_num = 0
for question in questions:
    print("----------------------------")
    print(question)
    for option in options[questions_num]:
        print(option)
    user_guess = input("Enter (A, B, C, D): ")
    guess.append(user_guess)
    if user_guess == answers[questions_num]:
        Score += 1
    questions_num += 1

print("----------------------------")
print("Quiz Completed!")
print(f"Your score is: {Score}/{len(questions)}")


print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guess:
    print(guess, end=" ")
print()

score = int((Score / len(questions)) * 100)
print(f"Your score is: {score}%")