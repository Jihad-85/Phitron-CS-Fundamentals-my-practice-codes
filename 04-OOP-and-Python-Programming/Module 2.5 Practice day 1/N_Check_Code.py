a,b = map(int,input().split())


arr = input()

bool = True



if arr[a] == '-' :
    for i in range(len(arr)):
        if i == a:
            continue
        if arr[i] == '-':
            bool = False
            break
else:
    bool = False

if bool:
    print('Yes')
else:
    print('No')


