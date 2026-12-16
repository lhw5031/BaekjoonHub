n = int(input())
have = list(map(int, input().split()))
m = input()
cards = list(map(int, input().split()))
dict = {}
result = []

for i in have:
    if i in dict:
        dict[i] += 1
    else:
        dict[i] = 1

for i in cards:
    result.append(dict.get(i, 0))

print(*result)