from src.generator import QuizGenerator

quiz = QuizGenerator()

questions = quiz.generate(
    "Cricket",
    "Medium"
)

for i, q in enumerate(questions, 1):

    print()

    print(f"Question {i}")

    print(q["question"])

    for k, v in q["options"].items():
        print(f"{k}. {v}")

    print("Answer:", q["answer"])

    print("Explanation:", q["explanation"])