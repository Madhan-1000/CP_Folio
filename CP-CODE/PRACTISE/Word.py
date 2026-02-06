s=str(input())
cap,sml=0,0
for x in s:
    if x==x.lower():
        sml+=1
    else:
        cap+=1
print(s.lower() if sml>=cap else s.upper())