import json
# from textwrap import indent

fobj = {
    "Name": "Clarke Kent",
    "Designaton": "Data Scientist",
    "Company": "Scale AI",
    "Experience": "Fresher",
    "Salary": 100000
}

print(fobj.items())
print()

for key, value in fobj.items():
    print(f"The value corresponding to the key '{key}' is '{value}' ;")

print('\n[1]\n')

json_strn = json.dumps(fobj)
print(json_strn)
print(type(json_strn))

print()

formatted_Fobj = json.dumps(fobj, indent=4)
print(formatted_Fobj)

print('\n[2]\n')

dobj = json.loads(json_strn)
print(dobj)
print(type(dobj))

print('\n[3]\n')


write_Json = open("firsthehe.json", "w")
json.dump(fobj, write_Json, indent=4)
write_Json.close()


with open("firsthehe.json", "r") as read_Json:
    c = json.load(read_Json)
    print(c)
    print(type(c))

print()

with open("firsthehe.json", "r") as read_Json:
    c = json.load(read_Json)
    obj = json.dumps(c, indent=4)
    print(obj)
    print(type(obj))
