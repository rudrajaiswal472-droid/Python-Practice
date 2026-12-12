# THE CALCULATOR

print("\n******simple calculator*****")

num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))

print("1.'addition'\n2.'substraction'\n3.'multiplication'\n4.'division'\n5.'floor division'\n6.'modules'")

enterd_choice = int(input("Enter a choice:"))

if enterd_choice == 1:
    print("The sum of",num1,"and",num2,"is",num1 + num2)

elif enterd_choice == 2:
    print("The substraction of ",num1,"and",num2,"is",num1-num2)

elif enterd_choice == 3:
    print("The multiplication of",num1,"and",num2,"is",num1 * num2 )

elif enterd_choice == 4:
    if num2 != 0:
        print("The division of",num1,"and",num2,"is",num1/num2)
    else:
        print("Number is not divided by 0")
    
elif enterd_choice == 5:
    print("The floor division of",num1,"and",num2,"is",num1//num2)

elif enterd_choice == 6:
    print("The modoules of",num1,"and",num2,"is",num1%num2)

else:
    print("Invalid value")


