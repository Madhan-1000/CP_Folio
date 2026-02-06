n,m=list(map(int,input().split()))
while m:
    m-=1
    if str(n)[-1]=="0":
        n=int(n/10)
    else:
        n-=1
print(n)