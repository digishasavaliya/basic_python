a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
c=int(input("Enter the number:"))

# if(b>c):
#     if(a>b):
#         print(a)
#     else:
#         print(b)
# else:
#     if(a>c):
#         print(a)
#     else:
#         print(c)

if(a>b and a>c):
    print(a)
elif(b>c):
    print(b)
else:
    print(c)