# class student:
#     def __init__(self,name):
#         self.name=name

# s1= student("digisha")
# print(s1.name)

# del s1.name
# print(s1.name)


class account:
    def __init__(self,acc_no,acc_pass):
        self.acc_no=acc_no
        self.__acc_pass=acc_pass
    
    def reset_pass(self):
        print(self.__acc_pass)

acc1=account("12345","abcde")

print(acc1.acc_no)
acc1.reset_pass()
# print(acc1.acc_pass)