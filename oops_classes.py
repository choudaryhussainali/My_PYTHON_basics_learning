# # class Students:
# #     name = ""

# # s1 = Students()
# # s1.name = "Hussain"
# # print(s1.name)


# class car:
#     color = "blue"

# car1 = car()


# # "CONSTRUCTOR" IS ALSO KNOW AN "__init__()" Function
# # The "self" is the reference to the current instance of the class which is being created


# class Students:
#     def __init__(self, fullname):
#         self.name = fullname
#         print("Adding  new student to database ->:")


# s1 = Students("Hussain")
# print(s1.name)

# s2 = Students("Ali")
# print(s2.name)

# s3 = Students("Qasim")
# print(s3.name)

# s4 = Students("Kashif")
# print(s4.name)



class Account:

    init_balance = 4000
    acc_no = 628736876

    def __init__(self):
        pass

    def Credit(self, amount):
        self.amount = amount
        self.balance = self.init_balance
        new_balance = (self.amount + self.balance)
        self.init_balance = new_balance
        print("your New balance is ", new_balance)


    def Debit(self, amount):
        self.amount = amount
        self.credit = self.init_balance
        new_balance = (self.credit - self.amount)
        self.init_balance = new_balance
        print("Your Balance after Debit is ", new_balance)

    

p1 = Account()
p1.Debit(1000)
print(p1.init_balance, "\nAcc_no ",  p1.acc_no)
