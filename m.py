fruits = ["Orange" ,"Mango" , "Banana" , "dragonfruit"]
print("The length of the fruits is:", len(fruits))
print("The second fruits is:", fruits[1])
print("The third fruits is:", fruits[-2])

fruits.append("Grapes")
print(fruits)

fruits.remove("Banana")
print(fruits)

fruits.sort()
print(fruits)

fruits.pop(2)
print(fruits)

fruits.reverse()
print(fruits)

print("Multiplication of list:", fruits * 3)

sliced = fruits[1:4]
print(sliced)