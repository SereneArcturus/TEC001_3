try:
    num = input("Enter your list of numbers here - can use spaces to separated: ").split()
    if num:
        num = [float(n) for n in num]
        print("The maximum number is: " + str(max(num)) + ", the minimum number is: " + str(min(num)))
    else:
        print("The list is not exist.")
except ValueError:
    print("Please enter again with valid numbers - can separated by using spaces.")
