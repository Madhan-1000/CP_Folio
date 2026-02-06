Lim,Bob=list(map(int,input().split()))
count=0
while Lim<=Bob:
    count+=1
    Lim*=3
    Bob*=2
print(count)