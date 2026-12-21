# 1. დაწერეთ პროგრამა რომელიც მომხმარებელს ჰკითხავს წონას(კგ) და სიმაღლეს(მ), შეყვანილი მონაცემების 
# საფუძველზე გამოითვლის BMI-ს(Body Mass Index). ფორმულა: წონა გაყოფილი სიმაღლის კვადრატზე
# თუ BMI ნაკლებია 19-ზე, გამოიტანეთ ინფო რომ ის არის underweight
# თუ BMI არის 19 და 25 შორის, გამოიტანეთ ინფო რომ ის არის normalweight
# თუ BMI მეტია 25-ზე, გამოიტანეთ ინფო რომ ის არის overweight
# try:
#     weight = float(input("Enter Your Weight in KGs: "))
#     height = float(input("Enter Your Height in Metres: "))

#     BMI = weight / height**2
#     if BMI<19:
#          print("You are underweight!")
#     elif BMI >= 19 and BMI <= 25:
#          print("You are NormalWeight!")
#     else:
#          print("You are overweight!")
 
# except ZeroDivisionError:
#     print("Your height can not be a 0!")

# except ValueError:
#     print("Please enter a valid number!")


# 2. დაწერეთ კალკულატორის პროგრამა, რომელიც მომხმარებელს შეეკითხება ორ რიცხვს და არითმეტიკულ ოპერატორს,
# შესაბამისი ოპერატორის საფუძველზე გამოითვლის ამ ორი რიცხვის შედეგს.

# n1 = float(input("Enter Your First Number: "))
# n2 = float(input("Enter Your Second Number: "))
# expression = input("Enter an arithmetic expression: ")

# if expression == '+':
#     print(f"answer: {n1 + n2}")
# elif expression == '-':
#     print(f"answer: {n1 - n2}")
# elif expression == '/':
#     print(f"answer: {n1 / n2}")
# elif expression == '//':
#     print(f"answer: {n1 // n2}")
# elif expression == '%':
#     print(f"answer: {n1 % n2}")
# elif expression == '*':
#     print(f"answer: {n1 * n2}")
# elif expression == '**':
#     print(f"answer: {n1 ** n2}")

# 3. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება 3 რიცხვს, ჯერ შეამოწმეთ ეს რიცხვები არ უდრიდეს ერთმანეთს,
# თუ რომელიმე ორი ერთმანეთს უდრის, დაპრინტეთ რომ შეიყვანოს განსხვავებული რიცხვები. თუ რიცხვები განსხვავებულია, 
# იპოვეთ ყველაზე დიდი რიცხვი. არ გამოიყენოთ max ფუნქცია!

# number1 = int(input("Enter Your Number 1: "))
# number2 = int(input("Enter Your Number 2: "))
# number3 = int(input("Enter Your Number 3: "))

# if number1 == number2  or number2 == number3 or number1 == number3:
#     print("ALL numbers should be DIFFERENT! ")
# else:
#     if number1 > number2 and number1 > number3:
#         print(f"The biggest number is: {number1}")
#     elif number2 > number1 and number2 > number3:
#         print(f"The biggest number is: {number2}")
#     else:
#         print(f"The biggest number is: {number3}")
        