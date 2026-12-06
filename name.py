animal=(1,0,0,1,0,1)
lion = 0
tiger = 0
for i in range(0, 6):
    if(animal[i]==1):
        tiger+=1
    else:
        lion+=1
if(lion>tiger):
    print("animal")
else:
    print("not animal")

