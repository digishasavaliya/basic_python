#unique& onorder
#list and dict not sotre into set bcz its mutable 
#set mutable but set na element immutable


collection={1,2,3,4,4,5,5,"hello","world","hello"}

print(collection)
print(type(collection))

print(len(collection))

empty_s={}#this is empty dict not set

empty_set=set()

print(type(empty_set))

print(type(empty_s))

empty_set.add(1)
empty_set.add(2)
empty_set.add(3)
empty_set.add(4)
empty_set.add("hi")
empty_set.add((1,2,3,4,5))

print(empty_set)

empty_set.remove(1)

print(empty_set)


