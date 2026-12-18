data_file = "profile.json"
try:
    with open("profile.json","r") as file:
        content = file.read()
        print(content)
except:FileNotFoundError
List_file = 'food.json'
try:
    with open("food.json","r") as g:
        data = g.read()
        print(data)
except:FileNotFoundError
print('file mil chuki hai,All the best')