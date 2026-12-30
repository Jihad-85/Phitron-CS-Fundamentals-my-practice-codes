number = [1,2,3,4,5,6,5]
person = {'name', 'age','class'}

# key value pair
# dictionary
# hash table
# overlap with set
# {key: value, key: value,key: value}
 
person = {'name': 'jihad', 'age': 20, 'class': 'human', 'address': 'dhaka'}

print(person)
print(person['name'])
print(person['age'])
print(person['class'])

print(person.keys())
print(person.values())

person['age'] = 22
person['name'] = "akash"
del person['class']
print(person)

#dictionary looping
for key, value in person.items():
    print(key,value)

for key, value in enumerate(person.items()):
    print(key,value)
