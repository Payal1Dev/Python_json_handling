import json
food = ["Apple","Banana","Mango","Lichi","Guava"]
# JSON file me save karna
with open("food.json","w") as k:
    json.dump(food,k,indent=5)
#JSON file se vvapas file read karna
with open("food.json","r") as f:
    data = json.load(f)
print(data)
print(type(data))