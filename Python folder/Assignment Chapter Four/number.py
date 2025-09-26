number = input("Enter a five-digit integer: ")

    
if not num.isdigit():
        print("Input must be a number.")
        
if len(num) != 5:
       print("Number must be exactly five digits long.")
       

if is_palindrome(num):
        print(f"{num} is a palindrome.")
    
else:
   
   print(f"{num} is not a palindrome.")