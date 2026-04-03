num=int(input("enter the number: "))
temp=num
n=0
while temp>0:
    digit=temp%10
    n+=1
    temp//=10
print(n)    