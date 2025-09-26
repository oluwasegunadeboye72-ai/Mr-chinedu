# Input a binary number as an integer
# Final decimal result
# Track the power of 2 (starting from right)
# Get the rightmost digit
# Convert to decimal
# print the sum

binary = int(input("Enter a binary number (only 0s and is):"))


decimal = 0

position = 0


while binary > 0:

    digit = binary % 10
    decimal += digit * (2 ** position)
    binary = binary // 10
    position += 1


print("Deciminal equivalent:", deciminal)
 
