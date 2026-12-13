n=input().split()
k={}
for i in range(0,len(n),2):
  k[n[i+1]]=n[i]
print(k)