n=int(input())
store=[]
for x in range(n):
    store.append(input().strip())
for x in range(n):
    if len(store[x])>10:
        store[x]=store[x][0]+str(len(store[x])-2)+store[x][-1]
    print(store[x])
    