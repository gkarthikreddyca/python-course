names = ["Asha", "Ravi", "Saanvi", "Arya"]
marks = [90, 75, 88]
print(dict(zip(names, marks)))
for name, mark in dict(zip(names, marks)).items():
    print(name, mark)

for i in range(5):
    print(f"Round {i}")


for n in range(5,0,-1):
    print(n, end=" ")
print()

word = "Python"
for ch in word:
    print(ch, end="")
print()

count = 1
while count <= 5:
    print(f"count: {count}")
    count += 1

for i in range(1,10):
    if i == 4:
        break
    print(i)


for i in range(1,10):
    if i == 4:
        continue
    print(i)

for row in range(1,4):
    for col in range(1,4):
        print(row * col, end=" ")
    print()

count = 0
total = 0
for n in range(1,11):
    if n % 2 == 0:
        count += 1
        total += n
print(count, total)


number = int(input("Enter number:"))
for n in range(1, 11):
    print(f"{number} x {n} = {number * n}")

secret = 7
while True:
    guess = int(input("Enter number:"))
    if guess == secret:
        print("correct")
        break
