
doubled = lambda a : a * 2
print(doubled(10))

squared = lambda a : a *a
result = squared(10)
result2 = doubled(20)
print(result, result2)


add = lambda a, b : a + b
sum = add(10, 50)

print(sum)

number = [1,2,3,4,5,6,7,8,9]

doublednum = map(lambda x: x * 2, number)
print(number)
print(list(doublednum))

squarnum = map(lambda x: x * x, number)
print(list(squarnum))


actors = [
    {'name': 'jihad' , 'age': 100},
    {'name': 'akash' , 'age': 50},
    {'name': 'fahim' , 'age': 250},
    {'name': 'sayem' , 'age': 40},
    {'name': 'alamin' , 'age': 60},
]

juniors = filter(lambda x: x['age'] > 50, actors)
print(list(juniors))

random = filter(lambda x: x['age'] %5 == 0, actors)
print(list(random))