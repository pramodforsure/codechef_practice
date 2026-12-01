# day_8
# VOWELTB_question_1
c = input()
if c in {'A', 'E', 'I', 'O', 'U'}:
    print("Vowel")
else:
    print("Consonant")
# ZCOSCH_question_2
r = int(input())
if 1 <= r <= 50:
    print(100)
elif 51 <= r <= 100:
    print(50)
else:
    print(0)
# CASHBACK_question_3
x = int(input())
if x < 200:
    print(x)
elif x >= 200:
    print(x-50)
# SHOPCHANGE_question_4
t = int(input())
for i in range(t):
    x = int(input())
    print(100-x)
# JCOINS_question_5
t = int(input())
for i in range(t):
    x, y = map(int, input().split())
    print((x*10)+(y*5))


#day 8 of consistently uploading my progress
