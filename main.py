import json
import os

if os.path.exists("detail.json"):
    with open("detail.json","r") as f:
        expenses = json.load(f)
        

else:
    expenses = []
    

amount = int(input("Enter amount :"))
category = input("Enter category :")
date =  int(input("Enter date : ddmmyy :"))
note = input("Enter any note :")

expenses.append({
    "amount": amount,
    "Category" : category,
    "Date" : date,
    "Note" : note
})

with open("detail.json","w") as f:
    json.dump(expenses,f,indent=4)

with open("detail.json","r") as f:
    content = f.read()
    print(content)

total = sum(expense["amount"]  for expense in expenses)
print(f"Total expense till now : {total}")
