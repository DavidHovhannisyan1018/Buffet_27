Yer=int(input("Please enter line length: "))
ner=input("Enter horizontal or vertical: ")
if ner=="Vertical" or ner=="vertical":
    for x in range(0, Yer):
        print("*")
elif ner=="Horizontal"  or ner=="horizontal":
    for x in range (0, Yer):
        print("*", end=" ")      