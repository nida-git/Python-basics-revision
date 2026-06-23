'''1. Write a function called calculate_area that takes base and height as an input and returns and area of a triangle. Equation of an area of a triangle is,
 area = (1/2)*base*height'''

base = int(input("Enter base of triangle: "))
height = int(input("Enter height of triangle: "))
def calculate_area(base, height):
    
    area = (1/2)*base*height
    return area

r = calculate_area(base,height)
print(f"The area of triange is {r}")

'''2. Modify above function to take third parameter shape type. It can be either "triangle" or "rectangle". Based on shape type it will calculate area. Equation of rectangle's area is
rectangle area=length*width
If no shape is supplied then it should take triangle as a default shape'''


base = int(input("Enter base: "))
height = int(input("Enter height: "))
shape = input("Enter shape : ")
def calculate_area(base, height,shape = "triangle" ):
    
    if shape == "rectangle":
        area = height*base
        return area
    elif shape == "triangle":
        area = (1/2)*base*height
        return area
    

r = calculate_area(base,height)
print(f"The area is {r}")

'''Write a function called print_pattern that takes integer number as an argument and prints following pattern if input number is 3
*
**
***
if input is 4 then it should print
*
**
***
****
Basically number of lines it prints is equal to that number. (Hint: you need to use two for loops)'''

def print_pattern(n):
    for x in range(0,n):
        s = "*"
        for y in range(x):
            s += "*"
        print(s)
print_pattern(3)
