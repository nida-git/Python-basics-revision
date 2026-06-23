'''1. We have following information on countries and their population (population is in crores),

Country	Population
China	143
India	136
USA	32
Pakistan	21
i. Using above create a dictionary of countries and its population
ii. Write a program that asks user for three type of inputs,
a. print: if user enter print then it should print all countries with their population in this format,
china==>143
india==>136
usa==>32
pakistan==>21
b. add: if user input add then it should further ask for a country name to add. If country already exist in our dataset then it should print that it exist and do nothing. If it doesn't then it asks for population and add that new country/population in our dictionary and print it
c.remove: when user inputs remove it should ask for a country to remove. If country exist in our dictionary then remove it and print new dictionary using format shown above in (a). Else print that country doesn't exist!
d. query: on this again ask user for which country he or she wants to query. When user inputs that country it will print population of that country.'''

inpt = input("Enter the input: ")

dict = {
    "China" : 143,
    "India" : 136,
    "USA" : 32,
    "Pakistan": 21
}
print(dict)
print(dir(dict))
def prnt_func() :
    for x in dict:
        print(f"{x}==>{dict[x]}")
def add_func(a,b):
    if a in dict:
        print("Country already exists")
    else :
        dict[f"{a}"] = b
        print(dict)

if inpt == "print":
    prnt_func()
elif inpt == "add":
    a = input("Enter the key : ")
    b = input("Enter value to add : ")
    add_func(a,b)
elif inpt == "remove":
    rem = input("Enter the country to remove: ")
    dict.pop(rem)
    prnt_func()
elif inpt == "query":
    qury = input("Enter the country for query: ")
    print(f"The country {qury} has population of {dict[qury]}")



