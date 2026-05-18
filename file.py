with open("practice.txt","w") as f:
    f.write("Hi everyone \n We are learning file I/O \n using java \n i like programming in java")


with open("practice.txt","r") as a:
    data = a.read()
    

new_data=data.replace("java","python")
print(new_data)

with open("practice.txt","w") as f:
    f.write(new_data)


with open("practice.txt","r") as a:
    data = a.read()
    if(data.find("learning")):
        print("found")
    else:
        print("not found")
    
