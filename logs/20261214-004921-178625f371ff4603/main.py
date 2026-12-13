n=list(map(int,input().split()))
k=int(input())
b=[]
for i in range(len(n)):
  for j in range(i+1,len(n)):
    if n[i]+n[j]==k:
      a=(n[i], n[j])
      if a not in b:
        b.append(a)
b.sort()
print(b)