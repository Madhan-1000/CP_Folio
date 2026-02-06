n=int(input())
x=str(input())
A=D=0
for c in x:
    if c=="A":
        A+=1
    else:
        D+=1
if A>D:
    print("Anton")
elif D>A:
    print("Danik")
else:
    print("Friendship")