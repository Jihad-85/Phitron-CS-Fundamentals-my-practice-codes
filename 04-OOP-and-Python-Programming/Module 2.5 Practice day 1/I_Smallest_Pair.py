t = int(input())


while t >0:
    t -= 1
    n = int(input())
    a = list(map(int, input().split()))

    temp = 100

    for i in range(n):
        for j in range(i + 1, n):
            if a[i] + a[j] + (j+1) - (i+1) < temp:
                temp = a[i] + a[j] + (j+1) - (i+1)
    print(temp)
