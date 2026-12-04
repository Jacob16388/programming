def average(a,b,c):
    return (a + b + c) / 3

score_1 = int(input("what was the first score?: "))
score_2 = int(input("what was the second score?: "))
score_3 = int(input("what was the third score?: "))
print(f"{average(score_1,score_2,score_3):.1f}")