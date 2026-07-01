likes = {
    "Ram": ["mango", "banana"],
    "Sita": ["apple"],
    "Ravi": []
}

def dislikes(person, fruit):
    if fruit not in likes.get(person, []):
        return True
    else:
        return False

def show_likes():
    found = False
    for person, fruits in likes.items():
        for fruit in fruits:
            print(f"{person} likes {fruit}")
            found = True
    if not found:
        print("No likes found")
    print("All likes:")

   
show_likes()

print("\nTesting 'not' (dislikes) predicate:")
print("Does Ram dislike apple?", dislikes("Ram", "apple"))
print("Does Sita dislike apple?", dislikes("Sita", "apple"))
print("Does Ravi dislike apple?", dislikes("Ravi", "apple"))
