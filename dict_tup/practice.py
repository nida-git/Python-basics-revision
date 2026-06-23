lis1 = [600,630,620]
lis2 = [1430,1490,1567]
lis3 = [234,180,160]
di = {
    "info":	lis1,
    "ril" : lis2,
    "mtl" : lis3
}

sum = 0
for lis in di.values():
    count = 0
    for x in lis:  
        while count < len(lis):
            sum += x
            count+= 1
        print(sum)
        break

