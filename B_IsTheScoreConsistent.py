def isPossibleScore(A, B, C, D):
    if A <= C and B <= D:
        return True
    return False

testcases = int(input())
answers = []
for i in range(testcases):
    A, B = map(int, input().split())
    C, D = map(int, input().split())
    if isPossibleScore(A, B, C, D):
        answers.append("POSSIBLE")
    else:
        answers.append("IMPOSSIBLE")

for answer in answers:
    print(answer)