dist=int(input())
steps=0
while dist>=5:
    dist-=5
    steps+=1
    
print(steps+1 if dist else steps)