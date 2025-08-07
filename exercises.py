# Exercise 0: Example
#
# Create a list called `example_list` and append three elements to it. Print each element using a loop.

def example_list_function():
    example_list = ['element1', 'element2', 'element3']
    for element in example_list:
        print(element)


# Exercise 1: List and Indexing
#
# Create a list named students containing at least three student names (strings).
# Assign the second student’s name to a variable named first_student.
# Assign the last student’s name to a variable named last_student.

def manage_students():
    students = ['Issra', 'Nooreen', 'Yasmeen']
    first_student = students[1]
    last_student = students[-1]
    return f"Second student: {first_student}, Last student: {last_student}"


# Exercise 2: Loop and String Concatenation
#
# Create a tuple named foods containing the same number of foods (strings) as there are names in the students list.
# Create a variable named meal and assign an empty string to it.
# Use a for loop to iterate over the strings in foods and append each string to meal.

def combine_foods():
    foods = ('Pizza', 'Burger', 'Pasta')
    meal = ''
    for food in foods:
        meal += food + ' '
    return meal.strip()


# Exercise 3: Slicing Tuples
#
# Using the slice operator, assign a new tuple containing only the last two food strings in the foods to a variable named last_two_foods.

def slice_foods():
    foods = ('Pizza', 'Burger', 'Pasta')
    last_two_foods = foods[-2:]
    return last_two_foods


# Exercise 4: Dictionaries and String Formatting
#
# Create a dictionary named home_town containing the keys of city, state, and population.
# Using the home_town dictionary, assign to a variable named home_town_message a string:
# “I was born in <city>, <state> - population of <population>”

def hometown_info():
    home_town = {
        'city': 'Riffa',
        'state': 'Bahrain',
        'population': 116250
    }
    home_town_message = f"I was born in {home_town['city']}, {home_town['state']} - population of {home_town['population']}"
    return home_town_message


# Exercise 5: Iterating Over Dictionary Items
#
# Define an empty list named home_town_items.
# Use a for loop to iterate over the key: value pairs in the home_town dictionary and append a string with the format "<key> = <value>"

def list_home_town_items():
    home_town = {
        'city': 'Bahrain',
        'state': 'Hidd',
        'population': 116250
    }
    home_town_items = []
    for key, value in home_town.items():
        home_town_items.append(f"{key} = {value}")
    return home_town_items

print("Exercise 0:")
example_list_function()

print("\nExercise 1:")
print(manage_students())

print("\nExercise 2:")
print(combine_foods())

print("\nExercise 3:")
print(slice_foods())

print("\nExercise 4:")
print(hometown_info())

print("\nExercise 5:")
print(list_home_town_items())
