thislist=["What do you call a cow with no legs? Ground Beef", "What do you call a bear with no teeth? A Gummy Bear", "Why was the mathbook sad? It had a lot of problems", "Why did the scarecrow get an award? Because he was outstanding in his field", "What do you call a fake noodle? An Impasta"]
import random

x=int(random.randrange(0,4))

if x==0:
    print(thislist[0])
elif x==1:
    print(thislist[1])    
elif x==2:
    print(thislist[2])
elif x==3:
    print(thislist[3])
elif x==4:
    print(thislist[4])        