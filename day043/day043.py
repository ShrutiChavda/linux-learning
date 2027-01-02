user_name=input("Enter your name: ")
age = int(input("Enter your age: "))


print(type(user_name))
print(type(age))

af=age+5
print(f"Hello {user_name}"+f" Your current age is {age}. "+f"Your age after 5 years will be {af}.")
