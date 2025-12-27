"""factorial 
   n! = n × (n-1) × (n-2) × ... × 1
   means 3!=3x(3-1)x(3-2)
         3!=3x2x1
   here from 1 the factorial will be started
"""
n=int(input("enter a number:"))
fact=1
if n<0: #here -ve numbers are not taken into consideration so we using if condition, if the -ve no. is given then the print statement given as output
    print("not executable")
else:
    i=1 #starting one the factorial will be started 
    while i<=n: # in these if n kantey i takuva untey while condition run avtundhi 
        fact=fact*i
        i+=1 #to continue the loop we use incrementation for i
    print("the factorial of a ", n,"is",fact)
    
    
