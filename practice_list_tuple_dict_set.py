p1={
    "table":("a piece of furniture","list of facts & figures"),
    "cat":"a small animal"
}
print(p1)

p2={"python","java","c++","python","js",
    "java","python","java","c++","c"}

print(p2)
print(len(p2))

dict={}
s1=float(input("Enter the marks of maths:"))
dict.update({"maths":s1})

s1=float(input("Enter the marks of science:"))
dict.update({"science":s1})
s1=float(input("Enter the marks of ss:"))
dict.update({"ss":s1})


print(dict)


p4={9,9.0}

print(p4)

p5={9,"9.0"}

print(p5)

p6={
    ("float",9.0),
    ("int",9)
}

print(p6)


