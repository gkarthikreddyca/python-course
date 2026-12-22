for n in range(1, 6):
    print(n, end=" ")
print()

for n in range(10, 0, -1):
    print(n, end=" ")
print()

for n in range(1, 11):
    print(5 * n, end=" ")
print()

#prints nothing
for n in range(3,3):
    print(n)

number = int(input("Enter a number: "))
for n in range(1, 11):
    print(f"{number} x {n} = {number * n}")

for row in range(1, 6):
    for col in range(row):
        print("*", end=" ")
    print()


number = int(input("Enter a number: "))
count = 0
while number >= 1:
    sum += number
    number -= 1 
print(count)

number = abs(int(input("Enter a number: ")))
count = 0
while True:
    number = number // 10
    count += 1
    if number == 0:
        break
print(count)

number = 0
while number < 20:
    number += 1
    if number % 3 == 0:
        continue
    print(number, end=" ")
print()


count = 0
while True:
    guess = int(input("Enter a number (0 to stop): "))
    if guess == 0:
        break
    else:
        count += guess
print(f"Total: {count}")


how_many = int(input("Enter how many numbers: "))
even = 0
for n in range(how_many):
    number = int(input(f"Enter number {n+1}: "))
    if number % 2 == 0:
        even += 1
print(f"Even: {even}")
print(f"Odd: {how_many - even}")
