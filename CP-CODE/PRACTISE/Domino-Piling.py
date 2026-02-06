m,n=list(map(int,input().split()))
if m*n%2==0:
    print(int(m*n/2))
    exit()
if m%2==0 and n%2==0:
    print(int(m*n/2))
elif m%2==1 and n%2==1:
    print(int(min(m,n)//2+((max(m,n)-1)*min(n,m))/2))