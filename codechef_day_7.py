# day_7
# INSTAGRAM_question_1
t = int(input())
for i in range(t):
    x, y = map(int, input().split())
    if x > 10*(y):
        print("yes")
    else:
        print("no")
# VOLCONTROL_question_2
t = int(input())
for i in range(t):
    x, y = map(int, input().split())
    minn = min(x, y)
    maxx = max(x, y)
    print(maxx-minn)
# HOTCOLD_question_3
t = int(input())
for i in range(t):
    c = int(input())
    if c > 20:
        print("hot")
    else:
        print("cold")
# FOOTCUP_question_4
t = int(input())
for i in range(t):
    x, y = map(int, input().split())
    if x == y and x > 0:
        print("yes")
    else:
        print("no")

# GOALS_question_5
t = int(input())
for i in range(t):
    x, y = map(int, input().split())
    if x == y and x > 0:
        print("yes")
    else:
        print("no")

# day 7 of consistently uploading my progress
# i did my practice but i forgot to push my code 

