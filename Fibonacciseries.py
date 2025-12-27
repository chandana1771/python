n=int(input("enter a number 1-20:"))
a,b=0,1
print("fibonacci series: ", end=' ')
for i in range(n):
    print(a,end='')
    a,b=b,a+b   