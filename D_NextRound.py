participants, place = map(int, input().split())

scores = list(map(int, input().split()))

limit = scores[place - 1]

counter = 0
for score in scores:
    if score > 0 and score >= limit:
        counter += 1

print(counter)