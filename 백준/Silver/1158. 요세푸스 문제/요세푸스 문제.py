n, k = map(int, input().split())
list = []
Deleted = []

for i in range(n):
    list.append(i + 1)

index = 0

while not len(Deleted) == n:
    index = (index + k - 1) % len(list)

    Deleted.append(list[index])
    list.remove(list[index])

print("<", end="")
print(", ".join(map(str, Deleted)), end="")
print(">", end="")