class student:
   
    def __init__(self,name,mark):
        self.name= name
        self.mark=mark


    def get_avg(self):
        sum=0
        for val in self.mark:
            sum+=val
        print("name is ",self.name,"avg score is ",sum/3)


s1=student("digisha",[99,98,100])
print(s1.get_avg())