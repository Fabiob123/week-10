#This is week 10
print("Hello class")
print("this is a simple calculator")
print("Hello", "hello")
num1 =4
num2 =5+5
name= "student"
result=num1+num2
print(num1,num2,name,result)

#Taking input from the user
age=(float(input("What is your age?")))


#Conditional Statements

if age <=0:
    print("You are not born yet")
elif age >18:
    print("you are a child")









# Student Grade Program

# Get student information
name = input("Enter the student's name: ")
score = float(input("Enter the test score (0–100): "))

# Determine letter grade
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

# Determine pass or fail
if score >= 60:
    result = "Pass"
else:
    result = "Fail"

# Display results
print("\nStudent Name:", name)
print("Score:", score)
print("Grade:", grade)
print("Result:", result)



