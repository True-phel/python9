# a = int(input("num a"))
# b = int(input("num b"))
# if a > b:
#     print(a,", is bigger")
# elif a < b:
#     print(b,", is bigger")
# else:
#     print(a,", is bigger")

# a, b, c = map(int, input().split(" "))

# if a > b:
#     if a > c:
#         print(a,"is the greatest")
#     elif a < c:
#         print(c ,"is the greatest")
#     else:
#         print("a = c")
# elif b > a:
#     if b>c:
#         print(a,"is the smallest")
#     elif b<c:
#         print(c ,"is the smalles")
#     else:
#         print("b = c")
# else:
#     print("a == b == c")


# a, b, c = map(int, input().split(" "))
# if a>b and a>c:
#     print(a)
# elif a>b and b>c:
#     print(b)
# elif c>a and c>b:
#     print(c)
# else:
#     print("a==b==c")


# for i in range(0, 10):
#     if type(i/2)=="int":
#         print(i)

suma = 0
a = int(input())

for i in range(a+1):
    suma += i

print(suma)