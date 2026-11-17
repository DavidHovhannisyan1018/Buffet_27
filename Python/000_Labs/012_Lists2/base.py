import random
thislist=[]
for x in range(0, 50):
    thislist.append(random.randrange(0, 50))
link=int(input("How many random numbers you want? "))
for y in range(0, link):
    print(thislist[y], end=", ")
