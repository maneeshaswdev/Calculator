try:

	num1 = float(input("Enter the first number: "))

    	operator = input("Enter the operator(+, -, *, /): ")
 
   	num2 = float(input("Enter the second number: "))
 
 
       
    if operator == '+':

                Result = num1 + num2

                print(f"Result: {num1} + {num2} = {Result}")
 
           elif operator == '-':
  
                 Result = num1 - num2
 
                 print(f"Result: {num1} - {num2} = {Result}")
 
           elif operator == '*':
  
                 Result = num1 * num2
  
                 print(f"Result: {num1} * {num2} = {Result}")
 
           elif operator == '/':
  
                if num2 != o:
    
                     Result = num1 / num2

                     print(f"Result: {num1} / {num2} = {Result}")
 
                else:
 
                      print("Error: Division by zero is not allowed.")
 
	else:
  
                        print("Invalid operator. Please use +, -, *, /.")

except ValueError:
  
       print("Invalid input. Please enter valid numbers.")

except Exception as e:

       print(f"An unexpected error occured: {e}")
 
       calculator()
