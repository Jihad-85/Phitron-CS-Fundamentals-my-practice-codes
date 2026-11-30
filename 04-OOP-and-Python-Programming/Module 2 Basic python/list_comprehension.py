numbers = [1, 4, 3, 2, 5,6,7,8,9,10]
odd = []
for num in numbers:
    if num % 2 != 0 and num % 5 == 0:
        odd.append(num)

print(odd)

odd_nums = [num for num in numbers if num % 2 != 0]

print(odd_nums)


players = [ 'jihad', 'akash', 'musab', 'fahim']
ages = [ 20, 21, 22, 23]
age_comb = []
for player in players:
    for age in ages:
        age_comb.append([player, age])
print(age_comb)

