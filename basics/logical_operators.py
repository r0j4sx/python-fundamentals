# logical operators: or, and, not
# bool: true or false
b1 = True
b2 = False

print(f"the type of variable of 'b1' is {type(b1)}");
print(f"the value of variable of 'b2' is {type(b1)}");
condition1 = True
condition2 = True
condition3 = False
print(condition1 and condition2)
if condition1 and condition2 and condition3:
    print("all conditions are satisfied")

print("pracice 2")
print(condition1 or condition2)
print(condition1 or condition3)

if condition1 or condition2 or condition3:
    print("one of the conditions is satisfied")

    condition1 = not condition2
    print(condition1)
    # conditon2 = False
    condition1 = True
    if not condition1 and condition2 or condition3:
        print("what is happening")

        int("logical operatot priority: ", False or True and True or False)
        int("logical operatot priority: ", False or True and False or False)
        int("logical operatot priority: ", True or False and False or False)