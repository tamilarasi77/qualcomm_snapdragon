
# Qualcomm Snapdragon AI Lab - Week 1
# Baseline Assessment: Computing and Digital Safety

questions = [
    {
        "question": "1. Which component is known as the brain of a computer?",
        "options": ["A. Monitor", "B. CPU", "C. Keyboard", "D. Mouse"],
        "answer": "B"
    },
    {
        "question": "2. Which of the following is an operating system?",
        "options": ["A. Python", "B. HTML", "C. Windows", "D. Google Chrome"],
        "answer": "C"
    },
    {
        "question": "3. Which device is used for permanent data storage?",
        "options": ["A. RAM", "B. Cache", "C. Register", "D. SSD"],
        "answer": "D"
    },
    {
        "question": "4. What is the main function of RAM?",
        "options": [
            "A. Temporary data storage",
            "B. Permanent data storage",
            "C. Printing documents",
            "D. Connecting to the internet"
        ],
        "answer": "A"
    },
    {
        "question": "5. Which file extension is commonly used for Python files?",
        "options": [".html", ".py", ".css", ".jpg"],
        "answer": "B"
    },
    {
        "question": "6. Which is the strongest password?",
        "options": [
            "A. 123456",
            "B. password",
            "C. subha123",
            "D. R@in7#Cloud92"
        ],
        "answer": "D"
    },
    {
        "question": "7. What should you do with a suspicious email link?",
        "options": [
            "A. Click immediately",
            "B. Forward to everyone",
            "C. Avoid clicking and verify the sender",
            "D. Enter your password"
        ],
        "answer": "C"
    },
    {
        "question": "8. What is the purpose of antivirus software?",
        "options": [
            "A. Create documents",
            "B. Detect and protect against malware",
            "C. Increase screen brightness",
            "D. Edit videos"
        ],
        "answer": "B"
    },
    {
        "question": "9. What does a software update help with?",
        "options": [
            "A. Security fixes and improvements",
            "B. Deleting all files",
            "C. Removing the operating system",
            "D. Disabling security"
        ],
        "answer": "A"
    },
    {
        "question": "10. What should you do before sharing personal information online?",
        "options": [
            "A. Share it publicly",
            "B. Check the website's trustworthiness",
            "C. Send it to unknown users",
            "D. Ignore privacy settings"
        ],
        "answer": "B"
    }
]

score = 0

print("QUALCOMM SNAPDRAGON AI LAB")
print("Computing and Digital Safety Assessment")
print("--------------------------------------")

for question in questions:
    print("\n" + question["question"])

    for option in question["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper().strip()

    while user_answer not in ["A", "B", "C", "D"]:
        user_answer = input(
            "Enter a valid option (A/B/C/D): "
        ).upper().strip()

    if user_answer == question["answer"]:
        score += 1
        print("Correct!")
    else:
        print("Incorrect.")

print("\n--------------------------------------")
print("ASSESSMENT COMPLETED")
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Incorrect Answers:", len(questions) - score)
print("Final Score:", str(score) + "/10")
print("--------------------------------------")
