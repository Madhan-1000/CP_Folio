s=str(input().strip(" "))
letters=set(s)

if len(letters)%2==1:
    print("IGNORE HIM!")
else:
    print("CHAT WITH HER!")