# # 1. Write a program to check whether the given number is in between 1 and 100 or not.
# num = int(input("Enter a number: "))
# if 1 <= num <= 100:
#     print(f"{num} is between 1 and 100")
# else:
#     print(f"{num} is not between 1 and 100")

# 2. Check whether the user input number is even or odd and display it to user.

# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print(f"{num} is an even number")
# else:
#     print(f"{num} is an odd number")

#  3. Write a program that asks the user for a number in the range of 1 to 12. The program should display the corresponding month, where 1=january, 2=february,3=march,4=april,5=may,6=june,7=july, 8=august,9=september,10=october,11=november,12=december. The program should display an error message if the user enters a number that is outside the range of 1 to 12.

# month_num = int(input("Enter a number (1-12): "))
#     if month_num == 1:
#         print("January")
#     elif month_num == 2:
#         print("February")
#     elif month_num == 3:
#         print("March")
#     elif month_num == 4:
#         print("April")
#     elif month_num == 5:
#         print("May")
#     elif month_num == 6:
#         print("June")
#     elif month_num == 7:
#         print("July")
#     elif month_num == 8:
#         print("August")
#     elif month_num == 9:
#         print("September")
#     elif month_num == 10:
#         print("October")
#     elif month_num == 11:
#         print("November")
#     elif month_num == 12:
#         print("December")
#     else:
#         print("Invalid input. Please enter a number between 1 and 12.")
# month_num = int(input("Enter a number (1-12): "))
# months = {
#     1: "January",
#     2: "February",
#     3: "March",
#     4: "April",
#     5: "May",
#     6: "June",
#     7: "July",
#     8: "August",
#     9: "September",
#     10: "October",
#     11: "November",
#     12: "December"
# }
# if month_num in months:                          #if jan in months.values():
#    print(months[month_num])

#    4. A school has following rules for grading system:

#     a. Below 25 - F

#     b. 25 to 45 - E

#     c. 45 to 50 - D

#     d. 50 to 60 - C

#     e. 60 to 80 - B

#     f. Above 80 - A

#     Ask user to enter marks and print the corresponding grade.


# marks = int(input("Enter the marks: "))
# if marks < 25:
#     print("Grade: F")
# elif marks < 45:
#     print("Grade: E")
# elif marks < 50:
#     print("Grade: D")
# elif marks < 60:
#     print("Grade: C")
# elif marks < 80:
#     print("Grade: B")
# else:
#     print("Grade: A")


# 5. Write a program to check whether a number is divisible by 7 or not.

# num = int(input("Enter a number: "))
# if num % 7 == 0:
#     print(f"{num} is divisible by 7")
# else:
#     print(f"{num} is not divisible by 7")

#    6. Write a program to accept two numbers and mathematical operators and

#         perform operation accordingly.

#             Like:

#             Enter First Number: 7

#             Enter Second Number : 9

#             Enter operator : +

#             Your Answer is : 16

# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# operator = input("Enter operator (+, -, *, /): ")
# if operator == "+":
#     result = num1 + num2
#     print(f"Your answer is: {result}")
# elif operator == "-":
#     result = num1 - num2
#     print(f"Your answer is: {result}")
# elif operator == "*":
#     result = num1 * num2
#     print(f"Your answer is: {result}")
# elif operator == "/":
#     if num2 != 0:
#         result = num1 / num2
#         print(f"Your answer is: {result}")
#     else:
#         print("Error: Division by zero is not allowed.")
# else:
#     print("Invalid operator. Please enter one of +, -, *, /.")

# 7. Write a Python program to check car loan eligibility:

#             Salary >= 50,000 and Credit Score >= 700: "Eligible"

#             Otherwise: "Not Eligible"
# salary = float(input("Enter your salary: "))
# credit_score = int(input("Enter your credit score: "))
# if salary >= 50000 and credit_score >= 700:
#     print("Eligible")
# else:
#     print("Not Eligible")

#  8. Write a Python program that takes an integer input n n.

#         From given number,

#         check if it is divisible by both 3 and 5, and print "FizzBuzz"

#         if true.

#         If the number is divisible only by 5, print "Buzz." If it is

#         divisible only by 3, print "Fizz."

#         Finally, if the number is not divisible by either 3 or 5,

#         print the number itself.

# num = int(input("Enter an integer: "))
# if num % 3 == 0 and num % 5 == 0:
#     print("FizzBuzz")
# elif num % 5 == 0:
#     print("Buzz")
# elif num % 3 == 0:
#     print("Fizz")
# else:
#     print(num)


# 9. Write a Python program that takes a character input and

# checks whether it is a vowel or consonant.
# char = input("Enter a character: ").lower()
# if char in "aeiou":
#     print(f"{char} is a vowel")
# elif char.isalpha():
#     print(f"{char} is a consonant")
# else:
#     print("Invalid input. Please enter a single alphabetic character.")

# 10. Write a Python program to input marks and determine the grade based on the following conditions:

# 90-100: A

# 80-89: B

# 70-79: C

# Below 70: Fail

# marks = int(input("Enter marks: "))
# if marks >= 90:
#     print("Grade: A")
# elif marks >= 80:
#     print("Grade: B")
# elif marks >= 70:
#     print("Grade: C")
# else:
#     print("Grade: Fail")

# 11. Write a Python program to categorize a person’s age:

# Age < 13: Child

# 13 <= Age <= 19: Teenager

# Age > 19: Adult
# age = int(input("Enter age: "))
# if age < 13:
#     print("Child")
# elif 13 <= age <= 19:
#     print("Teenager")
# else:
#     print("Adult")

# 12.Write a Python program to check if a given character is uppercase, lowercase, or a digit.
# char = input("Enter a character: ")
# if char.isupper():
#     print(f"{char} is an uppercase letter")
# elif char.islower():
#     print(f"{char} is a lowercase letter")
# elif char.isdigit():
#     print(f"{char} is a digit")
# else:
#     print("Invalid input. Please enter a single character.")

# 13. Write a Python program that takes a color as input ("Red", "Yellow", "Green") and outputs the corresponding action ("Stop", "Get Ready", "Go").
# color = input("Enter a traffic light color (Red, Yellow, Green): ").lower()
# if color == "red":
#     print("Stop")
# elif color == "yellow":
#     print("Get Ready")
# elif color == "green":
#     print("Go")
# else:
#     print("Invalid input. Please enter Red, Yellow, or Green.")

# 14. Write a Python program to check eligibility for a job based on age and experience:

# Age > 18 and Experience >= 2 years: Eligible

# Otherwise: Not Eligible

# age = int(input("Enter your age: "))
# experience = int(input("Enter your years of experience: "))
# if age > 18 and experience >= 2:
#     print("Eligible")
# else:
#     print("Not Eligible")

# 15. Write a Python program to give advice based on the temperature:

# Temperature > 30°C: "It's hot, stay hydrated!"

# Temperature between 15-30°C: "Enjoy the weather!"

# Temperature < 15°C: "It's cold, wear warm clothes!"

# temp = float(input("Enter the temperature in °C: "))
# if temp > 30:
#     print("It's hot, stay hydrated!")
# elif 15 <= temp <= 30:
#     print("Enjoy the weather!")
# else:
#     print("It's cold, wear warm clothes!")

# 16. Write a Python program that takes a menu option ("Pizza", "Burger", "Pasta") and prints its price:

# Pizza: $10

# Burger: $7

# Pasta: $8

# menu_option = input("Enter a menu option (Pizza, Burger, Pasta): ").lower()
# if menu_option == "pizza":
#     print("Price: $10")
# elif menu_option == "burger":
#     print("Price: $7")
# elif menu_option == "pasta":
#     print("Price: $8")
# else:
#     print("Invalid input. Please enter Pizza, Burger, or Pasta.")

# 17. Write a Python program to select players based on height:

# Height >= 6 feet: Selected

# Height < 6 feet: Not Selected

# height = float(input("Enter height in feet: "))
# if height >= 6:
#     print("Selected")
# else:
#     print("Not Selected")

# 18. Write a Python program to check if a person is eligible to watch a movie based on their age:

# Age >= 18: Allowed

# Age < 18: Not Allowed

# age = int(input("Enter your age: "))
# if age >= 18:
#     print("Allowed")
# else:
#     print("Not Allowed")

# 19. Write a Python program to check login credentials:

# Username: "admin", Password: "password123"

# If correct, print "Access Granted"; otherwise, print "Access Denied."

# username = "admin"
# password = "password123"
# entered_user = input("Enter username: ")
# entered_pass = input("Enter password: ")

# if entered_user == username and entered_pass == password:
#     print("Access Granted")
# else:
#     print("Access Denied")

# 20. Write a Python program that takes a month number (1–12) and outputs the corresponding season:

# 12, 1, 2: "Winter"

# 3, 4, 5: "Spring"

# 6, 7, 8: "Summer"

# 9, 10, 11: "Autumn"
# month_num = int(input("Enter a month number (1-12): "))
# if month_num in [12, 1, 2]:
#     print("Winter")
# elif month_num in [3, 4, 5]:
#     print("Spring")
# elif month_num in [6, 7, 8]:
#     print("Summer")
# elif month_num in [9, 10, 11]:
#     print("Autumn")
# else:
#     print("Invalid input. Please enter a number between 1 and 12.")
