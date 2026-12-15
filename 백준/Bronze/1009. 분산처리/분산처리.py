T = int(input())

for _ in range(T):

    a, b = map(int, input().split())

    if b%4 == 0:
        a = a**4
    else:
        a = a**(b%4)
    
    a = a%10
    if a == 0:
        a = 10
    print(a)