import math

# Prompt the user to choose which calculator they want to use
# Either an investment calculator or a bond calculator
print("Choose either 'investment' or 'bond' from the menu below to proceed:")
print("investment - to calculate the amount of interest you'll earn on your investment")
print("bond - to calculate the amount of money you'll pay on your home loan")

# Ask the user to input the choice
choice = input("Enter your choice: ").lower()

# If the user chose investment
if choice == "investment":
    deposit = float(input("Enter the amount you are depositing: "))
    rate = float(input("Enter the interest rate (as %): "))
    years = int(input("Enter the number of years you plan to invest for: "))
    interest_type = input("Choose either 'simple' or 'compound' interest: ").lower()

    r = rate / 100  # convert percentage to decimal

    if interest_type == "simple":
        total_amount = deposit * (1 + r * years)
    elif interest_type == "compound":
        total_amount = deposit * math.pow((1 + r), years)
    else:
        print("Invalid interest type")
        exit()

    print("Total amount after", years, "years is:", round(total_amount, 2))

# If user chose bond
elif choice == "bond":
    present_value = float(input("Enter the present value of the house: "))
    interest_rate = float(input("Enter the interest rate (as %): "))
    months = int(input("Enter the number of months you plan to repay the bond for: "))

    i = (interest_rate / 100) / 12  # monthly interest rate
    repayment = (i * present_value) / (1 - (1 + i) ** (-months))

    print(f"Your monthly repayment is: {repayment:.2f}")

# If user input is invalid
else:
    print("Invalid choice")