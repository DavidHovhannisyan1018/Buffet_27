symbol=input("What symbol u wanna use: ")
width=int(input("What is the width of your box: "))
height=int(input("What is the height of box: "))
for y in range(0, height):
    
    for x in range(1, width):
        print(symbol, end=" ")
    print(symbol)