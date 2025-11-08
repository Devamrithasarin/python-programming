my_list = ["Apple", "Banana", "Cherry"]
print(my_list)

numbers = [10, 20, 30, 40]
print(numbers)

#mixed data types
mixed = ["Hello", 99, 3.14, True ]
print(mixed)

#empty list
empty_list = []
print(len(empty_list))

#accessing elements frobn list - indexing
fruits = ["Apple", "Banana", "Cherry", "Mango"]

#access first item
first_item = fruits[0]
print("first item:", first_item)

third_item = fruits[2]
print("third item:", third_item)

last_item = fruits[3]
print("last item:", last_item)

#access last item using negative index
last_item_alt = fruits[-1]
print("last item using negative index:", last_item_alt)

#updating list items
fruits = ["Apple", "Banana", "Cherry", "Mango"]

fruits[1] = "Blueberry"
print(fruits)

fruits[-1] = "Kiwi"
print(fruits)

fruits[0] = "Grapes"
print(fruits)

#adding item to a list

#create empty list
fruits = []

#append method
fruits.append("Apple")
fruits.append("Banana")
fruits.append("Cherry")
print(fruits)

#insert method
fruits.insert(1,"Orange")
print(fruits)

#extend method
fruits.extend(["Mango", "Kiwi"])
print(fruits)

#removing items from list
colours = ["red", "green", "blue", "yellow", "purple"]
print(colours)

#remove by value
colours.remove("green")
print(colours)

#remove by index - pop
colours.pop(2)
print(colours)

colours.pop()
print(colours)

#clear the list
colours.clear()
print(colours)

countries = ["India", "Canada", "Japan", "Brazil"]
print(countries)

#for loop
for each_country in countries:
    print("I want to visit" + each_country)

for i in range(len(countries)):
    print("country at index" + str(i) + ":" + countries[i])

#while loop
index = 0
while index < len(countries):
    print(countries[index])
    index += 1


