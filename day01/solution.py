import sys

puzz = input()
L = list(map(int, sys.stdin.read().split()))

dic = {}
for i in L:
    if i not in dic:
        dic[i] = 1
    else:
        dic[i] += 1


# Part 1
d1 = dict(dic)
max1 = max(d1, key=d1.get)
d1.pop(max1)
max2 = max(d1, key=d1.get)
d1.pop(max2)
max3 = max(d1, key=d1.get)
print(int(max1) * int(max2) * int(max3))


# Part 2
d2 = dict(dic)
min1 = min(d2, key=d2.get)
d2.pop(min1)
min2 = min(d2, key=d2.get)
d2.pop(min2)
min3 = min(d2, key=d2.get)
print(int(min1) * int(min2) * int(min3))
