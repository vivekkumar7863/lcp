def lcp(l):
    p=l[0]
    for i in range(len(p)):
        for j in l:
            if i==len(j) or p[i]!=j[i]:
                return p[:i]
    return p 
l=["flower","flight","flow"]
res=lcp(l)
print(res)        




