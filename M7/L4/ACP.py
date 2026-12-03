# Armstrong Number Checker
print("===== ARMSTRONG NUMBER CHECKER =====")

# TODO 1: Ask for a number with input() and save it in number.
#         Keep it as text. Do not use int() here.
num=input("enter the number")


# TODO 2: Count the digits.
#   2a: Save len(number) in digit_count.
#   2b: Print "Number of digits: " and the count, using an f-string.

digit_count=int(len(num))
total = 0

# TODO 3: Loop through each digit in number.
for digit in num:
     power = int(digit) ** digit_count
#   3b: Print "<digit> to the power <digit_count> = <power>"
     print(f"{digit} to the power{digit_count}",power)
#   3c: Add power to total using +=
     total+=power

# TODO 4: Show the result.
#   4a: Print "Sum of the powers = <total>"
#   4b: If total equals int(number), print "<number> is an Armstrong number."
#       Otherwise print "<number> is not an Armstrong number."
print("Sum of the powers =",total)
if(int(num)==total):
 print(f"{num} is an amstrong number")
else:
 print(f"{num}is not an amstrong number") 