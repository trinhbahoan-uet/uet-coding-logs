n=list(map(int,input().split()))
a=[]
n.sort()
for i in n:
  a.append(n.count(i))
b=0
for j in range(len(a)):
  if a[j]>b:
    b=a[j]
    c=j
print(n[c])