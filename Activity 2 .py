def Divide(ourDividend, ourDivisor):

    sign = (-1 if((ourDividend < 0) ^ (ourDivisor < 0)) else 1)    
    ourDividend = abs(ourDividend)
    ourDivisor = abs(ourDivisor)

    qoutienNumber = 0
    tempNumber = 0

    for i in range(31, -1, -1):

        if (tempNumber + (ourDivisor << i)):
            tempNumber += ourDivisor << i
            qoutienNumber |= 1 << i

        if sign ==-1 :
            qoutienNumber=-qoutienNumber
            return qoutienNumber

a = int(input("enter a for a/b :"))
b = int(input("Enter b for a/b : ")) 
print("Result of",a,"/",b,"is",Divide(a, b))