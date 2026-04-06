#Convert Celsius to Fahrenheit and vice versa.
print("print the temparature")
t=float(input())
mode=input("enter mode c/f:")
f=(t*9/5)+32
c=(f-32)*5/9
if mode==f:
    print (c)
else:
    print(f)
