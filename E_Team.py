problems = int(input())

implement = 0
for i in range(problems):
    a, b, c = map(int, input().split())
    if a+b+c >= 2:
        implement += 1

print(implement)
