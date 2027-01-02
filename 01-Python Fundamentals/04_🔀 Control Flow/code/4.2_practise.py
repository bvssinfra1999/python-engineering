# Conditional Statements - Practice


# ==================================================
# 1. Number classification
# ==================================================

a = int(input("Enter a whole number: "))

if a > 0:
    if a % 2 == 0:
        print("Positive even")
    else:
        print("Positive odd")
elif a < 0:
    if a % 2 == 0:
        print("Negative even")
    else:
        print("Negative odd")
else:
    print("Zero")


# ==================================================
# 2. Largest of 3 numbers
# ==================================================

a, b, c = 10, 25, 15

if a == b == c:
    print("All are equal")
elif a >= b and a >= c:
    print("A is largest", "B also" if a == b else "C also" if a == c else "")
elif b >= a and b >= c:
    print("B is largest", "C also" if b == c else "")
else:
    print("C is largest")


# ==================================================
# 3. Divisible by 3 and 5
# ==================================================

a = int(input("Enter a number: "))

if a % 15 == 0:
    print("Divisible by both 3 & 5")
elif a % 3 == 0:
    print("Divisible by 3")
elif a % 5 == 0:
    print("Divisible by 5")
else:
    print("Divisible by neither")


# ==================================================
# 4. Leap year
# ==================================================

year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap year")
else:
    print("Not a leap year")


# ==================================================
# 5. Grade from marks
# ==================================================

marks = 95

if marks < 0 or marks > 100:
    grade = "Invalid marks"
elif marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 50:
    grade = "C"
elif marks >= 35:
    grade = "D"
else:
    grade = "Fail"

print(grade)


# ==================================================
# 6. Triangle type
# ==================================================

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a > 0 and b > 0 and c > 0 and a + b > c and b + c > a and c + a > b:
    print("Valid triangle")

    if a == b == c:
        print("Equilateral triangle")
    elif a == b or b == c or c == a:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")
else:
    print("Invalid triangle")


# ==================================================
# 7. Calculator using match-case (Python 3.10+)
# ==================================================

a = 10
b = 20

operation = input("Enter an operator (+, -, *, /): ")

match operation:
    case "+":
        print(a + b)
    case "-":
        print(a - b)
    case "*":
        print(a * b)
    case "/":
        if b != 0:
            print(a / b)
        else:
            print("Cannot divide by zero")
    case _:
        print("Unknown operation")


# ==================================================
# 8. Electricity bill
# ==================================================

units = int(input("Enter units used: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = 100 * 5 + (units - 100) * 7
else:
    bill = 100 * 5 + 100 * 7 + (units - 200) * 10

print(f"Total bill: {bill}")


# ==================================================
# 9. ATM withdrawal
# ==================================================

a_bal = float(input("Enter account balance: "))
w_amo = float(input("Enter withdrawal amount: "))

if a_bal <= 0:
    print("Withdrawal not possible")
elif w_amo <= 0:
    print("Withdrawal amount must be positive")
elif w_amo % 100 != 0:
    print("Withdrawal must be a multiple of 100")
elif w_amo > a_bal:
    print("Insufficient balance")
else:
    print("Withdrawal successful")
    print(f"Remaining balance: {a_bal - w_amo}")


# ==================================================
# 10. Login check
# ==================================================

correct_username = "admin"
correct_password = "python123"

user_name = input("Enter username: ")
password = input("Enter password: ")

if user_name != correct_username:
    print("Login unsuccessful")
elif password != correct_password:
    print("Login unsuccessful")
else:
    print("Login successful")