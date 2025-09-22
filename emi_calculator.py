def calculate_emi(principal, annual_rate, tenure_years):
    monthly_rate = annual_rate / (12 * 100)
    tenure_months = tenure_years * 12

    if monthly_rate == 0:  # Interest-free loan
        emi = principal / tenure_months
    else:
        emi = (principal * monthly_rate * (1 + monthly_rate) ** tenure_months) / ((1 + monthly_rate) ** tenure_months - 1)

    total_payment = emi * tenure_months
    total_interest = total_payment - principal

    return emi, total_payment, total_interest

print("                       EMI Calculator                       ")
print("------------------------------------------------------------")

try:
    principal = float(input("\nEnter loan amount (P): "))
    annual_rate = float(input("Enter annual interest rate (in %): "))
    tenure_years = int(input("Enter loan tenure (in years): "))

    if principal <= 0 or annual_rate < 0 or tenure_years <= 0:
        print("Please enter valid positive values.")
        exit()
except ValueError:
    print("Invalid input. Please enter numeric values.")
    exit()

emi, total_payment, total_interest = calculate_emi(principal, annual_rate, tenure_years)

print(f"\nLoan Amount (P): {principal:.2f}")
print(f"Annual Interest Rate: {annual_rate:.2f}%")
print(f"Loan Tenure: {tenure_years} years")

print(f"\nMonthly EMI: {emi:.2f}")
print(f"Total Payment (Principal + Interest): {total_payment:.2f}")
print(f"Total Interest Payable: {total_interest:.2f}")
