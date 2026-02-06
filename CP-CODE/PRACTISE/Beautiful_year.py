n=int(input())

for x in range(n+1,9999):
    if len(str(x))==len(set(str(x))):
        print(x)
        break