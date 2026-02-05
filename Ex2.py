try:
    inches = float(input("Enter length here - in inches: "))
    if inches < 0:
        print("Length can't be negative.")
    else:
        print("The centimeter after changing is:", inches * 2.54)
except ValueError:
    print("Enter again with a valid number.")
