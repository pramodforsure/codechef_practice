# day_10
# BLUEBLACK_question_1
a, b = map(int, input().split())
if a < b:
    print(a*3)
elif a == b:
    print(a*2)
else:
    print(a+b)
# VALENTINE_question_2
t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    print((x//y))
# MYSERVE_question_3
t = int(input())
for _ in range(t):
    p, q = map(int, input().split())
    if ((p+q)//2) % 2 == 0:
        print('alice')
    else:
        print('bob')
# WTRMIXING_question_4
t = int(input())
for _ in range(t):
    a, b, x, y = map(int, input().split())
    if a - y <= b <= a + x:
        print("YES")
    else:
        print("NO")

# CHEFEREN_question_5
t = int(input())
for _ in range(t):
    n, a, b = map(int, input().split())
    print((n // 2) * a + ((n + 1) // 2) * b)

#day 10 of consistently upoading my progress
