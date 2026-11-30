numbers = [1,4,3,2,5]

numbers.append(6)

print(numbers)

numbers.insert(6, 7)

print(numbers)

numbers.remove(3)

print(numbers)

last = numbers.pop()
print(last)
print(numbers)

if 1 in numbers:
    index = numbers.index(1)
    print(index)

numbers.sort()

print(numbers)

numbers.reverse()

print(numbers)
