a,b = map(int, input().split())

lucky = []

for i in range(a, b + 1):
    s = str(i)
    ok = True

    for ch in s:
        if ch != '4' and ch != '7':
            ok = False
            break

    if ok:
        lucky.append(str(i))

if lucky:
    print(*lucky)
else:
    print(-1)