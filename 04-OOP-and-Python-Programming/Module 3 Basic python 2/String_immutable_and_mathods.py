name = 'jihadul\'s islam' #escape
name2 = "sakib khan"
name3 = """
  jihadul islam
  sakib khan
  akash islam
"""

print(name)

for char in name2:
    print(char)

print(name2[4])
print(name2[2:5])
print(name[-3])

print(name[::-1])

if 'akash' in name3:
    print('exists')

print(name3.lower())