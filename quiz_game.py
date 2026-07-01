questions = [
    ("Capital of India?", ["A. Mumbai","B. Delhi","C. Chennai","D. Kolkata"], "B"),
    ("Python was created by?", ["A. James Gosling","B. Guido van Rossum","C. Dennis Ritchie","D. Elon Musk"], "B"),
    ("2 + 5 = ?", ["A. 5","B. 6","C. 7","D. 8"], "C"),
    ("Keyword to define a function?", ["A. function","B. define","C. def","D. fun"], "C"),
    ("Largest planet?", ["A. Earth","B. Mars","C. Jupiter","D. Venus"], "C")
]

score = 0
print("=== QUIZ GAME ===")
for q, opts, ans in questions:
    print("\n"+q)
    for o in opts:
        print(o)
    user = input("Answer: ").strip().upper()
    if user == ans:
        print("Correct!")
        score += 1
    else:
        print("Wrong! Correct answer:", ans)

print(f"\nFinal Score: {score}/{len(questions)}")
