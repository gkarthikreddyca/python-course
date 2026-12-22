#Problem-1

#Name
print("Karthik")
#City
print("Toronto")
#Course
print("Python")

#Problem-2
size = 30
price = 29.99
item = "jeans"
discount_available = False

print(size, type(size))
print(price, type(price))
print(item, type(item))
print(discount_available, type(discount_available))

#Problem-3
first_name = input("First name: ")
last_name = input("Last name: ")
print(f"First name: {first_name}")
print(f"Last name: {last_name}")
print(f"{first_name} {last_name}")


#Problem-4
first_number =  int(input("First number: "))
second_number =  int(input("Second number: "))
print(f"Sum : {first_number + second_number}")
print(f"Difference : {first_number - second_number}")
print(f"Product : {first_number * second_number}")
print(f"Division : {first_number / second_number}")
print(f"Remainder : {first_number % second_number}")


#Problem-5
amount = float(input("Enter amount in dollars: "))
rate = 85
print(f"Amount in rupees: {amount * rate:.2f}")


#Problem-6
name = input("Enter name: ")
print(f"In caps: {name.upper()}")
print(f"In small letters: {name.lower()}")
print(f"name length: {len(name)}")
print(f"Replaced space with _ : {name.replace(' ','_')}")

#Problem-7
word = "PYTHON"
print(word[0])
print(word[-1])
print(word[0:3])
print(word[::-1])  #[start:stop:step] default step is 1, step as -1 walks backwards through the whole word.

#Problem-8
age = int(input("Enter your age: "))
if age >= 18:
    print("You can vote")
else:
    print("Not yet")

#Problem-9
number = int(input("Enter number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")


