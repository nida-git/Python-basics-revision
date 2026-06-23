'''2. You are given following list of stocks and their prices in last 3 days,

Stock	Prices
info	[600,630,620]
ril	[1430,1490,1567]
mtl	[234,180,160]

i. Write a program that asks user for operation. Value of operations could be,
    a. print: When user enters print it should print following,
    info ==> [600, 630, 620] ==> avg:  616.67
    ril ==> [1430, 1490, 1567] ==> avg:  1495.67
    mtl ==> [234, 180, 160] ==> avg:  191.33

    b. add: When user enters 'add', it asks for stock ticker and price. If stock already exist in your list (like info,ril etc) then it will append the price to the list. Otherwise it will create new entry in your dictionary. For example entering 'tata' and 560 will add tata ==> [560] to the dictionary of stocks.'''
lis1 = [600,630,620]
lis2 = [1430,1490,1567]
lis3 = [234,180,160]
li = []
dict = {
    "info":	lis1,
    "ril" : lis2,
    "mtl" : lis3
}

def calc_avg(li):
    sum = 0
    for x in li:
        sum += x
    avg = sum/3
    return avg



def add(a,b):
    if a in dict:
        print("The entered stock already exists")
    else :
        li.append(b)
        dict[a] = li
        prnt_func()

print(dict)
def prnt_func() :
    for x in dict:
        print(f"{x}==>{dict[x]} ==> avg:{round(calc_avg(dict[x]),2)}")

inpt = input("Enter an option print or add: ")
if inpt == "print":
    prnt_func()
elif inpt == "add":
    x = str(input("Enter a stock ticker: "))
    y = input("Enter price: ")
    add(x,y)



