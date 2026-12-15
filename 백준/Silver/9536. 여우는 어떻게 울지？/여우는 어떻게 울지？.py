T = int(input())

for _ in range(T):
    list = input().split()
    dict = {}
    result = []

    while True:
        a = input()

        if a == "what does the fox say?":
            break
        else:
            add = a.split()

        if add[0] not in dict:
            dict[add[0]] = add[2]

    for i in list:
        if i not in dict.values():
            result.append(i)

    print(*result)