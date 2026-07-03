# Are used to store data in key value pair
# unordered,muteable,don't allow duplicate
"""
bio={
    "name":"Awais",
    "age":20,
    "gpa":3.63
}
print(bio["name"])
print(bio["age"])
print(bio["gpa"])

# to assign new valu to any key

bio["name"]="ALi"
bio["age"]="19"
bio["gpa"]="3.5"
print(bio)


# nested dictionary 

student={
    "name":"Awais",
    "score":{
        "phy":90,
        "chem":87,
    }
}
print(student)
print(student["score"])
print(student["score"]["chem"])



# methods of dictionary
# keys(return all keys)

bio={
    "name":"Awais",
    "age":20,
    "gpa":3.63
}
print(bio.keys())

#dictionary can be converted into list by type casting
print(list(bio.keys()))
print(len(list(bio.keys())))

# values( return all values)
print(bio.values())

# items(return all key value pair a s tupple)

print(bio.items())

# get(pass key to get its value)
print(bio.get("name"))

# update(enter new key in a dictionary)
bio.update({"city":"Gojra"}) 
print(bio)

"""