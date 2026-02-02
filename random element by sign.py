# 3,1,-2,-5,2,-4

arr = [3,1,-2,-5,2,-4]

possitive = []
negative =[]

for i in arr:
    if i>0:
        possitive.append(i)
    else :
        negative.append(i)    

print(possitive)
print(negative)

for p,n in zip(possitive,negative):
    print(p,n,end=" ")
