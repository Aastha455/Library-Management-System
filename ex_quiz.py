import random
o = ['+','-','*','/']
score=0
questions=[]
n=int(input('enter number of questions: '))
for i in range(n):
    d={}
    a =int(random.uniform(30,80))
    b =int(random.uniform(10,40))
    op = random.choice(o)
    ques = f'What is {a} {op} {b} ?'
    print(ques)
    uans = int(input())
    cans = 0
    match op:
        case '+':
            cans = a+b
        case '-':
            cans = a-b
        case '*':
            cans = a*b
        case '/':
            cans = a//b
    if cans == uans:
        score+=1
        question = {'Question': ques, 'Your answer is': uans}
    else:
        question = {'Question': ques, 'Your answer is': uans, 'Correct Answer is': cans}
    questions.append(question)

print('Score is', score)
print('Summary is:')
for question in questions:
    for key, value in question.items():
        print(f'{key}: {value}')
    print()