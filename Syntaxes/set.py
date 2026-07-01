set1 = {1,1,2,2,3,2,4}
set2 = set() # for empty set
print(type(set2))
print(type(set1))
print(set1)

# set method :
set2.add(5)
set2.add(5)
set2.add("Rahul kunainta")
print(set2) # same elements whill be only one time

set1.add((6,7,8,))
print(set1)

set1.remove(2) #return set without removed elements
print(set1)

set1.clear() #clear whole set
print(set1)

set2.pop() # remove random elements
print(set2) 

set3 = {1, 8, 2, 6, 3, 4,}
set4 = { 1, 3, 5, 6, 4, 9}
print(set3.union(set4)) #combines both set values return new

print(set3.intersection(set4)) #combine common value and return new


