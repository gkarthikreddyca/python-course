s = set("hello")
print(s)


s = {1, 2}
s.add(3)
s.add(4)
print(s)
s.update([5,6])
print(s)


a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a | b) # a | b
print(a & b) # a & b
print(a - b) # a - b
print(a ^ b)


python = {"Asha", "Ravi", "Kiran"}
java = {"Ravi", "Meena", "Kiran"}
print(sorted(python & java)) # both
print(sorted(python - java)) # only python
print(sorted(python | java)) # anyone
text = "the cat and the dog and the bird"
words = text.split()
print(words)
print(len(words), len(set(words)))
