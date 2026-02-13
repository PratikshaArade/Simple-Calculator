def add(number1,number2):
    return number1+number2

def sub(number1,number2):
    return number1-number2

def mul(number1,number2):
    return number1*number2

def divide(number1,number2):
    return number1/number2

def avg(number1,number2):
    return (number1+number2)/2


print("Please select a operation : "\
      "1.Addition \n"\
      "2.Substraction \n"\
      "3.Multiplication \n"\
      "4.Division \n"\
      "5.Average \n" )

select = int(input("Select the operation from 1,2,3,4,5:")) 

number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))

if select == 1:
    print(number1,"+",number2,"= " ,\
          add(number1,number2))
    
elif select == 2:
    print(number1,"-",number2,"= " ,\
          sub(number1,number2))
        
elif select == 3:
    print(number1,"*",number2,"= " ,\
          mul(number1,number2))
        
elif select == 4:
    print(number1,"/",number2,"= " ,\
          divide(number1,number2))

elif select == 5:
    print("(",number1,"+",number2,")","/","2","= " ,\
          avg(number1,number2))
    
else:
    print("Invalid input! Pls select other operation ")

    