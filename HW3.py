# . მოცემულია ტექსტი:
sentence = "Python is an interesting programming language"

# შეასრულეთ შემდეგი მოქმედებები:
# 1. დაბეჭდეთ სტრინგის სრული სიგრძე.
print(len(sentence))
# 2. დაბეჭდეთ პირველი 10 სიმბოლო.
print(sentence[:10])
# 3. დაბეჭდეთ ბოლო 10 სიმბოლო.
print(sentence[-10:])
# 4. შეცვალეთ interesting სიტყვით powerful.
sentence = sentence.replace("interesting", "powerful")
print(sentence)
# 5. დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
print(sentence.upper())
# 6. დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.
print(sentence.lower())

# 2. შექმენით შემდეგი ცვლადები(შემოაყვანინეთ მომხმარებელს):
 
name = input("Name: ")
surname = input("Surname: ")
age = int(input("Age: "))
city = input("City: ")
favorite_language = input("Favorite programming language: ")
hobby = input("Hobby: ")
print()
# თქვენი ცვლადების გამოყენებით დაბეჭდეთ ქვემოთ მოცემული ფორმატის მსგავსი ტექსტი:
# ========== MY PROFILE ==========

# Name: Giorgi Beridze
# Age: 22
# City: Tbilisi
# Favorite programming language: Python
# Hobby: Reading books

print(f'{"="*8} My Profile {"="*8}')
print()
print(f'Name: {name+' '+surname}\nAge: {age}\nCity: {city}\n', end="")
print(f'Favorite Programming language: {favorite_language}\nHobby: {hobby}')