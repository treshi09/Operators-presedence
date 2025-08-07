#Three cyclists are riding at the speed of 10,20,30 km/h. find the average and compare which cyclist is riding slower than the average speed?

a=10
b=20
c=30

average_speed = (a+b+c)/3
print("The average speed is:", average_speed)
if a < average_speed:
    print("Cyclist 1 is riding slower than the average speed.")
    if b < average_speed:
        print("Cyclist 2 is riding slower than the average speed.")
        if c < average_speed:
            print("Cyclist 3 is riding slower than the average speed.")