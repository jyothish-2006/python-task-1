n=int(input())
s=set()
while n>0:
    reminder=n%10
    if remainder not in s:
        s.add(remainder)
    n=n//10
print(len(s))
