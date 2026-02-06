n=int(input())
x=0
for _ in range(n):
    y=input().strip()
    if y=="++X" or y=="X++":
        x+=1
    elif y=="--X" or y=="X--":
        x-=1
print(x)