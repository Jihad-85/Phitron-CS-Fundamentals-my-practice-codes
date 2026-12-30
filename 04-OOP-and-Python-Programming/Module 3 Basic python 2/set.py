# list -- > []
# set -- > {}
# touble -- > ()

numbers = [1,5,6,9,8,12,1,2,55,55,99,8,8,5,2,3]

print(numbers)

numset = set(numbers)

print(numset)

numset.add(200)
print(numset)

numset.remove(55)
print(numset)

for item in numset:
    print(item)

if 99 in numset:
    print("exists")

a = {1,3,4,5}
b = {1,2,3,5,5,6,7,8}  

print(a & b)
print(a | b)