# 36. Faylga yozish
with open("test.txt", "w") as f:
    f.write("Hello")

# 37. Fayldan o‘qish
with open("test.txt", "r") as f:
    print(f.read())

# 38. Exception handling
try:
    a = int(input())
    print(10/a)
except:
    print("Xatolik!")

# 39. Lambda funksiya
square = lambda x: x*x
print(square(5))

# 40. Map ishlatish
lst = list(map(int, input().split()))
print(list(map(lambda x: x*2, lst)))
