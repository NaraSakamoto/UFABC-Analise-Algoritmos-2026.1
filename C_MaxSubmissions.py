def maxSubmissions(minutes):
    return minutes*60 / 30

testcases = int(input())
answers = []
for i in range(testcases):
    minutes = int(input())
    answers.append(int(maxSubmissions(minutes)))
    
for answer in answers:
    print(answer)