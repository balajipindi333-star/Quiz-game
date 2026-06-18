# Quiz Game Project

questions = [
    {
       
       "question": "1. How many T20 International centuries has Suryakumar Yadav scored?",
       "options": ["A. 2", "B. 4", "C. 6", "D. 5"],
       "answer": "B"

    },

    {
       "question": "2. Which country won the ICC T20 World Cup in 2007, 2024, and 2025?",
       "options": ["A. Australia", "B. England", "C. India", "D. Pakistan"],
       "answer": "C"
    },

    {
        "question": "3. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. /* */", "C. --", "D. #"],
        "answer": "D"
    },

    {
        "question": "4. Which country won the 2011 ICC ODI World Cup?",
        "options": ["A. Australia", "B. Sri Lanka", "C. India", "D. England"],
        "answer": "C"
    },

    {
        "question": "5. What is 5 + 3 ?",
        "options": ["A. 8", "B. 7", "C. 16", "D. 9"],
        "answer": "A"
    },

    {
        "question": "6. Which data type stores multiple values?",
        "options": ["A. int", "B. float", "C. list", "D. string"],
        "answer": "C"
    },

    {
        "question": "7. After how many years did RCB win their first IPL trophy?",
        "options": ["A. 16 Years", "B. 18 Years", "C. 100 Years", "D. 19 Years"],
        "answer": "B"
    }
]

score = 0

print("===== QUIZ GAME =====")

for q in questions:

    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Enter option (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")
        print("Correct option is:", q["answer"])

# Final Result

print("\n===== RESULT =====")

print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Wrong Answers:", len(questions) - score)

percentage = (score / len(questions)) * 100

print("Percentage:", percentage, "%")

if percentage >= 50:
    print("Status: PASS")
else:
    print("Status: FAIL")