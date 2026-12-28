num2=1
num1=int(input())
print(str(num1)+"단 구구단")
for num2 in range(1,10+1,1):
    print(str(num1)+"*"+str(num2)+"="+str(num1*num2))
