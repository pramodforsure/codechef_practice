# day_6
# OCTATHON_question_1
x = int(input())

if x < 3:
    print("GOLD")
elif x < 6:
    print("SILVER")
else:
    print("BRONZE")

# NEIREM_question_2
n = int(input())
print(100-n)
# ONEMORE_question_3
t = int(input())

for _ in range(t):
    x = int(input())
    if x > 24:
        print("YES")
    else:
        print("NO")

# FIVECOIN_question_4
n = int(input())
if n < 5:
    print(n)
if n == 5:
    print(1)
if n > 5:
    print(n-5+1)
# TASTEDEC_question_5
t = int(input())
for i in range(t):
    x, y = map(int, input().split())
    if (2*x > 5*y):
        print("chocolate")
    elif (2*x == 5*y):
        print("either")
    else:
        print("candy")


#day 6 of uploading my progress consistently
