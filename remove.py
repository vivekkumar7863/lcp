def remove_duplicate(s):
    r=[]
    for i in s:
        if i not in r:
            r.append(i)
    return r 
s=[1,2,3,4,4,2,5]
res=remove_duplicate(s)
print(res)       






