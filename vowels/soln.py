arr=list(map(int, input().split()))
first=second=-999999

for i in arr:
    if i>first:
        second=first
        first=i
    elif i>second and i!=first:
        second =i
print(second)