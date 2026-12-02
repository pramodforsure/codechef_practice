# day_9
# TABLETS_question_1
t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    if y >= 3 * x:
        print("YES")
    else:
        print("NO")
# MULTITAB_question_2
t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    if y >= 3 * x:
        print("YES")
    else:
        print("NO")
# EMAILREM_question_3
n, u = map(int, input().split())
print(n-u)
# SIXFRIENDS_question_4
t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    if x < y and (x*3) < (y*2):
        print(x*3)
    else:
        print(y*2)
# VIDEOWORTH_question_5
t = int(input())
for _ in range(t):
    s = int(input())
    print(24000*s)


# day 9 of consistently uploading my progress
