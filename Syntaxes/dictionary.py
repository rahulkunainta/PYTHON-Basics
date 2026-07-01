student = {
    "Name" : "Rahul Kunainta",
    "Roll_No" : 69,
    "Department" : "BTech",
    "Branch" : "CSE",
    "Subjects" : {
        "python" : 201,
        "ds" : 200,
        "ca" : 204,
    }
}
print(student.keys()) # return all keys
print(student.values()) # return all values / it returns all keys with values inside the nested dictonary
print(list(student.items())) # returns all (key,value) pairs as tuples
print(student.get("Department")) # returns the key according to the value 
pairs = list(student.items()) #returns fule list in form of pairs of name and value 
print(pairs[0])

print(student.get("student2"))
student.update({"city" : "chandigarh", "Department" : "cse"})
print(student)
