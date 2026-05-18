#key value pair
#dictinary mutable
#in this dictinary key data type is tuple string number bool all immutable

info={
    "key":"value",
    "name" : "digisha",
    "age":20,
    "marks":[50,60,70],
    "topic":("tuple","list")
}

print(info)
print(type(info))
print(info["name"])

info["name"]="digishasavaliya"

print(info["name"])

nulldict={}
print(nulldict)


nesteddict={
    "name":"abs",
    "subject":{
        "maths":99,
        "chemistry":95
    }
}
print(nesteddict)
print(nesteddict["name"])
print(nesteddict["subject"]["maths"])


print(info.keys())
print(len(info))

print(info.values())

print(info.items())

print(list(info.items()))

pairs=list(info.items())
print(pairs[0])

print(info["name"])
print(info.get("name"))

#print(info["name2"])#error
print(info.get("name2"))#no error none


info.update({"city":"surat"})

print(info)



