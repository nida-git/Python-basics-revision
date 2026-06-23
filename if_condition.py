'''1. Using following list of cities per country,
india = ["mumbai", "banglore", "chennai", "delhi"]
pakistan = ["lahore","karachi","islamabad"]
bangladesh = ["dhaka", "khulna", "rangpur"]
i. Write a program that asks user to enter a city name and it should tell which country the city belongs to
ii. Write a program that asks user to enter two cities and it tells you if they both are in same country or not. For example if I enter mumbai and chennai, it will print "Both cities are in India" but if I enter mumbai and dhaka it should print "They don't belong to same country"'''

india = ["mumbai", "banglore", "chennai", "delhi"]
pakistan = ["lahore","karachi","islamabad"]
bangladesh = ["dhaka", "khulna", "rangpur"]

a = input("Enter a city name :")
if a in india:
    print("The city is in India")
elif a in pakistan:
    print("The city is in Pakistan")
elif a in bangladesh:
    print("The city is in Bangladesh")
else :
   print("I won't be able to tell you which country is in! Sorry!")

b1 = input("Enter city1: ")
b2 = input("Enter city2: ")
if b1 in india and b2 in india:
    print ("both cities are in India ")
elif b1 in pakistan and b2 in pakistan:
    print ("both cities are in Pakistan ")
elif b1 in bangladesh and b2 in bangladesh:
    print ("both cities are in Bangladesh ")
else :
    print("They don't belong to same country")

'''Write a python program that can tell you if your sugar is normal or not. Normal fasting level sugar range is 80 to 100.
Ask user to enter his fasting sugar level
If it is below 80 to 100 range then print that sugar is low
If it is above 100 then print that it is high otherwise print that it is normal'''


sugar = int(input("Enter your sugar level: "))
if sugar < 80:
    print("Sugar is low ")
elif sugar > 100:
    print("Sugar is high")
else:
    print("Sugar is normal")