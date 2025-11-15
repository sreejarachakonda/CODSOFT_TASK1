print("choose an operation")
print("1.Addition")
print("2.substraction")
print("3.Division")
print("4.Modulus")
num1 = float(input("Enter a number :"))
num2 = float(input("Enter an another number :"))
choice = input("Enter your choice(1/2/3/4/5) :")
if choice == "1":
    result = num1+num2
    print("Addition of 2 number is : ",result)
elif choice == "2":
    result = num1-num2
    print("Substraction of 2 numbers is : ",result)
elif choice == "3":
    if num2 != 0:
            result = num1/num2 
            print("Division pf 2 numbers is : ",result)

    else:
        print("Division with zero is not possible")
elif choice == "4":
     result = num1*num2
     print("Multiplication of 2 numbers : ",result)
elif choice == "5":
     result = num1%num2
     print("Modulus of 2 numbers is : ",result)
else:
     print("Invalid choice,please try again!!!")
