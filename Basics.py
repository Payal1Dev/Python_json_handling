#Python data ko JSON file me dalan 
import json
profile = {
    "name" : "Payal",
    "Language" :"Python",
    "Level" : "Beginner"
}
with open("profile.json","w") as file:
    json.dump(profile,file,indent=4)
import json
with open("profile.json","r") as file:
    loded_data = json.load(file)
print("Loaded data",loded_data)
print("Name",loded_data["name"])
print("Language",loded_data["Language"])
print('Data type',type(loded_data))