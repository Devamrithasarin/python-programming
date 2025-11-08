#basic function
def greet():
    print("Welcome to Python functions!")

greet()
greet()
greet()

# greeting with name
def greet_user(name):
    print("hello,",name)

greet_user("Ramesh")
greet_user("Raj")
greet_user("salman")

#square function
def square(num):
    return num*num

result = square(7)
print("Square:", result)
print(square(10))
print(square(100))

#add functions
def add(a,b):
    return a+b

result = add(7,9)
print("Addition:", result)

#maximum of two numbers
def get_max(a,b):
    if a>b:
        return a
    else:
        return b

max_value = get_max(40,30)
print("maximum", max_value)

#calling functions inside a loop
def greet_user(name):
    print("Hello," + name + "!")

names = ["Alice", "Bob", "Charlie"]
for name in names:
    greet_user(name)

#functions with default values - ex. guest
def greet_default(name="Guest"):
    print("Hello," , name)

greet_default()
greet_default("Ravi")


