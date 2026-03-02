'''class BankAccount:
    def __init__(self,account_no,Balance):
        self.x=account_no
        self.y=Balance
    def deposite_amount(self):
        print("Enter the deposite amount")
        amount=int(input())
        print(f"your account is deposited with {amount}")
        self.k=self.y+amount
        print(f"Your available balance is{self.k}")
    def withdraw(self):
        print("Enter the amount to withdraw ")
        self.w_amount=int(input())
        print(f"Withdraw amount is {self.w_amount}")
        self.m=self.k-self.w_amount
        print(f"Your available balance is{self.m}")
    def Balance(self):
        print(f"Account number:{self.x}")
        print(f"Current available balance is{self.m}")
c1=BankAccount(3453,1000)
c1.deposite_amount()
c1.withdraw()
c1.Balance()
'''
import pandas as pd
#n= {"Name": ["pavithra" ,"bharathi", "paranthaman",'balaji','leka','janani','akash'],
  # "Age":[32,30,34,27,29,25,23]}
#df=pd.DataFrame(n)
#print(df)
import csv
df= pd.DataFrame({"Name": ["pavithra" ,"bharathi", "paranthaman",'balaji','leka','janani','akash'],
   "Age":[32,30,34,27,29,25,23],"city":["chennai",'bangalore','tvmalai','vaniyambadi','karlambakkam','ranipet','t.nagar']})
df.to_csv('data.csv',index=False)
# print("CSV file created successfully!")
data=pd.read_csv('data.csv')
# print(data)
# df.to_json('js.json',index=False)
# print("Json file created successfully!")
# jdata=pd.read_json('js.json')
# print(jdata)
#df.head()
df = pd.read_csv("data.csv", sep=";")