"""
Module 03: Input, Output & Type Casting

What this file shows:
    Part 1. Output       -> print() and f-strings
    Part 2. Input        -> input() always gives text (str)
    Part 3. Type casting -> changing text into int or float

Before control flow, we spend more time on input, output, data types
and type conversion. Be patient, and dry run the code: guess each
output on paper first, then run the file and compare.

Run it:
    python 3_Input_Output.py
"""

# ============================================================
# PART 1: OUTPUT
# print() shows values on the screen.
# ============================================================
print("### Part 1: Output with print()")

# An f-string starts with f. Python replaces {name} with its value.
my_name = "Venkata Babburi"
print(f"My name is {my_name}")

# Numbers work inside an f-string too.
# Feet and inches are kept apart, because 5.11 would mean 5.11 feet,
# which is not the same as 5 feet 11 inches.
height_feet = 5
height_inches = 11
print(f"My height is {height_feet} feet {height_inches} inches")

# With text, * means "repeat", not "multiply".
last_name = "Babburi"
print(f"String repeated twice: {last_name * 2}")
print("-" * 50)  # the same trick draws a line

# Two ways to print the same result.
table_of = 2
multiplied_by = 50
result = table_of * multiplied_by

print(table_of, "*", multiplied_by, "=", result)   # commas add the spaces
print(f"{table_of} * {multiplied_by} = {result}")  # f-string: easier to read
print()  # an empty print() gives a blank line


# ============================================================
# PART 2: INPUT
# input() waits for the user to type something and press Enter.
# ============================================================
print("### Part 2: Input with input()")

city = input("Enter your city: ")
print(f"You live in {city}")
print()

# input() ALWAYS gives text (str), even when the user types a number.
text_1 = input("Enter whole number 1: ")
text_2 = input("Enter whole number 2: ")

print(type(text_1), type(text_2))
print(f"Without casting: {text_1 + text_2}")  # + joins text: "10" + "20" is "1020"
print()


# ============================================================
# PART 3: TYPE CASTING
# Casting changes a value from one type to another.
# ============================================================
print("### Part 3: Type casting")

# int() makes a whole number.
# It gives a ValueError for text such as "2.5" or "abc".
int_1 = int(text_1)
int_2 = int(text_2)
print(type(int_1), type(int_2))
print(f"After casting to int: {int_1 + int_2}")
print()

# float() makes a decimal number. It accepts both "2.5" and "10".
# Here input and casting are done together, which is the usual way.
decimal_1 = float(input("Enter decimal number 1: "))
decimal_2 = float(input("Enter decimal number 2: "))
print(type(decimal_1), type(decimal_2))
print(f"After casting to float: {decimal_1 + decimal_2}")


# ============================================================
# REMEMBER
#   1. print() shows a value, input() reads a value.
#   2. input() always gives str.
#   3. Cast with int() or float() before doing maths.
# ============================================================