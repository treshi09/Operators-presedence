#We would have learned of the BODMAS rule in mathematics while giving preference to the operators. We have a similar rule in Python and that is PEMDAS. Where,

#P means parentheses

#E means exponent

#M means multiplication

#D means division

#A means addition

#S means Subtraction

a = 12
b = 3
c = 4
d = 9

answer =  b**c + d/ b*c + a
print("The answer is:" ,answer)



n=int(input("Enter the numerator"))
d=int(input("Enter the denominator"))
if n%d==0:
    print("The division is possible")
else:
    print("The division is not perfectly divisible")