name = "Will"
age = 34
favorite_color = "blue"

print (f"My name is {name}, I am {age} years old, and my favorite color is {favorite_color}.")

#score = int(input("Enter your score: "))
#if score >= 90:
    #print("You got an A!")
#elif score >= 80:
   # print("You got a B!")
#elif score >= 70:   
    #print("You got a C!")
#else:   
    #print("You got an F.")

multi_line_string = """This is a multi-line string.
It can span multiple lines.
You can use triple quotes to create it."""

print(multi_line_string)

word = "Snaggletooth"
print(word[0])  # prints 'S'
print(word[1])  # prints 'n'

exclamation = "Wow!" * 3
print(exclamation)  # prints 'Wow!Wow!Wow!'

word = "supercalifragilisticexpialidocious"
print(len(word))  # prints 34

sentence = "   The quick brown fox jumps over the lazy dog. "
print(sentence.upper())
print(sentence.strip())
print(sentence.replace("fox", "cat"))
print(sentence.split())

import random

first_names = ["Alice", "Bob", "Charlie", "David"]
last_names = ["Smith", "Johnson", "Williams", "Jones"]

random_first_name = random.choice(first_names)
random_last_name = random.choice(last_names)

print(f"Randomly selected name: {random_first_name} {random_last_name}")
print(random.choice(first_names) + " " + random.choice(last_names))

milk = 3
eggs = 2
coffee = 9

total_cost = milk + eggs + coffee
print(f"The total cost of milk, eggs, and coffee is: ${total_cost}")

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

weather = input("What is the weather like today? ")
mood = input("How are you feeling today? ")

if weather.lower() == "sunny" and mood.lower() == "happy":
    print("It's a beautiful day! Enjoy the sunshine!")
elif weather.lower() == "rainy" and mood.lower() == "sad":
    print("Just take a nap, sweetie.")
elif weather.lower() == "rainy" and mood.lower() == "happy":
    print("Might be nice to stay inside and read a book.")
else:
    print("Some outside time might be nice to lift your mood!")

import random

secret_number = random.randint(1, 10)
guess = int(input("Guess a number between 1 and 10: "))

while guess != secret_number:
    if guess < secret_number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    guess = int(input("Guess a number between 1 and 10: "))

print("Congratulations! You guessed the secret number!")

def remove_char(s):
    return s[1:-1]

def minimum(arr):
    return min(arr)
    
# Trying to average the class points with my points to see if I did better than the average.    
def better_than_average(class_points, your_points):
    average = (sum(class_points) + your_points) / (len(class_points) + 1)
    return your_points > average
    
def repeat_str(repeat, string):
    repeated_string = string * repeat
    return repeated_string

#help me write a function that finds the first element of an array that is not consecutive. The function should return the first non-consecutive number or null if all numbers are consecutive.


def summation(num):
    num_array = list(range(1, num + 1))
    return sum(num_array)

#given an array, write a function that sums only the positive numbers in the array and returns the sum. If there are no positive numbers, return 0.
def positive_sum(arr):
    return sum(x for x in arr if x > 0)

my_list = ["apple", "banana", "cherry"]

my_list.insert(1, "orange")  # Insert "orange" at index 1

print(my_list)  # Output: ['apple', 'orange', 'banana', 'cherry']

del my_list[2]  # Delete the element at index 2 ("banana")
print(my_list)  # Output: ['apple', 'orange', 'cherry']

num_list = [1, 2, 3, 4, 5, 6]

subset = num_list[2:5]  # Get elements from index 2 to 4 (5 is exclusive)
print(subset)  # Output: [3, 4, 5]

fruits = ["apple", "banana", "cherry", "date"]
print(fruits[0])

print(fruits[-1])  # Access the last element using negative indexing

fruits.append("elderberry")  # Add a new element to the end of the list
print(fruits)  # Output: ['apple', 'banana', 'cherry', 'date', 'elderberry']

fruits.insert(1, "fig")  # Insert "fig" at index 1
print(fruits)  # Output: ['apple', 'fig', 'banana', 'cherry', 'date', 'elderberry']

fruits.remove("banana")  # Remove "banana" from the list
print(fruits)  # Output: ['apple', 'fig', 'cherry', 'date', 'elderberry']

del fruits[0]
print(fruits)  # Output: ['fig', 'cherry', 'date', 'elderberry']

citrus_fruits = fruits[1:3]  # Get a subset of the list (elements at index 1 and 2)
print(citrus_fruits)  # Output: ['cherry', 'date']

len(fruits)  # Get the length of the list

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0][1])  # Access the element at row 0, column 1 (value is 2)

book_list = []

book1 = input("Enter the title of the first book: ")
book2 = input("Enter the title of the second book: ")
book3 = input("Enter the title of the third book: ")

book_list.append(book1)
book_list.append(book2)
book_list.append(book3)

book_list.sort()  # Sort the list alphabetically

print(book_list)