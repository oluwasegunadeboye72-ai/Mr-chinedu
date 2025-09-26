# Ask the user for the target sum
# initialize the running total
# Get reading numbers until the total > the target
# print the sum




target = int(input("Enter the target number: "))

total = 0

while total < target:
   
   number = int(input("Enter a number: "))
   total += number

print("Reached the target! Total sum is:", total)	