f=open("demo.txt","r")
data=f.read()
print(data)
print(type(data))
f.close()

# a=open("demo.txt","w")
# a.write("i am engineer")

a=open("demo.txt","a")
a.write("i am engineer 1 2 3 \n 1234")

b=open("sample.txt","w")
b.close()

import os
os.remove("sample.t xt")