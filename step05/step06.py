def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif  score >= 70:
        return "C"
    else:
        return "fail"
score = int(input("what score did you get: "))
print(f"you got a {letter_grade(score)}")
