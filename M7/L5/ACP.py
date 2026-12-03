#Febonacci Series using recursion
def febonacci(length,n,n1):
#for i in range(length+1):
 n2=n+n1
 print(n2)
 n=n1
 n1=n2
 if length>0:
  febonacci(length-1,n,n1)
 else:
  return
n=0
n1=1
length=int(input("enter the length of the series"))
print(n)
print(n1)
febonacci(length,n,n1)
print()


  

