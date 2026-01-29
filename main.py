import sys

lst = sys.stdin.read().strip().split()
total = 0
H = int(lst[1])
for i in range(2, 2 + int(lst[0])):
    if int(lst[i]) <= H:
        total += 1
print(total)
