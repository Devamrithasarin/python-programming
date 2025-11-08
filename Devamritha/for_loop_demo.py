fruits = ["apple", "banana", "mango", "cherry"]
for fruit in fruits:
    print(fruit)

for number in range(1, 7):
    print(number)

text = "good morning"
for letter in text:
    print(letter)

#break statement in for loop
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    if fruit == "banana":
        break
    print(fruit)

#continue statement
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
     if fruit == "banana":
         continue
     print(fruit)