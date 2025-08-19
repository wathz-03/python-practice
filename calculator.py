print("----Simple Calculator----")

#numbers input
n1 = int(input("Enter first number:"))
n2 = int(input("Enter second number:"))

#available options
print("Choose Operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")


#user choice
choice = input("Enter choice (1,2,3,4):")

if choice == '1' :
  print("Result = ", n1 + n2)
elif choice == '2' :
  print("Result = ", n1 - n2)
elif choice == '3' : 
  print("Result = ", n1 * n2)
elif choice == '4' :
  if n2 != 0:
    print("Result = ", n1 / n2)
  else:
    print("Error cannot divid by zero.")
else: 
  print("Invalid choice")
