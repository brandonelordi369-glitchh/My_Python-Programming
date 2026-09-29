questions = [
    ("Who is Roman Reigns?", "WWE Wrestler", "Batsmen", "Tribal Thief", "Politician", 1),
    ("What is the Capital of The Netherlands?", "Berlin", "Amsterdam", "Zurich", "Dublin", 2),
    ("What is the SquareRoot of 576?", "23", "18", "34", "24", 4),
    ("Which one of these is the smallest country in world?", "Vatican City", "Haryana", "Japan", "Monaco", 1),
    ("What is the chemical symbol of Gold?", "Fe", "Au", "Ag", "Cu", 2),
    ("Which programming language was created by Graydon Hoare?", "Zig", "C", "Rust", "GoLang", 3),
    ("How many bones are there in an adult human body?", "300", "238", "206", "201", 3),
    ("Where is the Temple of Duryodhana located?", "Agra", "Delhi", "Ranchi", "Kollam", 4),
    ("What is the Cube of 33?", "35937", "45397", "23337", "99297", 1),
    ("Who is the original Captain Marvel?", "Carol Danvers", "Shazam!", "Kamala", "Monica Rambeau", 2)
]

points = 0

for question in questions:
    print(question[0])
    print(f"1. {question[1]}\n2. {question[2]}\n3. {question[3]}\n4. {question[4]}")

    answer = int(input("Your Answer: "))
    if answer == question[5]:
        points += 1
        print("Correct Answer!")
    else:
        print(f"Incorrect!, the correct answer was {question[5]}..\nBetter Luck Next time..")
        break

if points == 10:
    print("5 crore! 5 crore! AAJAO.. AAJAO.. AAJAO...")
