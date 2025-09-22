# EMI Calculator

This Python script calculates the **Equated Monthly Installment (EMI)** for a loan, along with the **total payment** and **total interest payable**.

---

## What Is an EMI Calculator?

An EMI calculator helps determine the fixed monthly amount you need to pay to repay a loan. It uses the formula:

EMI = [P × r × (1 + r)^n] / [(1 + r)^n – 1]

Where:
- P = Principal loan amount  
- r = Monthly interest rate (annual rate / 12 / 100)  
- n = Loan tenure in months  

If the interest rate is 0%, the EMI is simply:  
EMI = P / n  

---

## Example

- Loan Amount (P): 1,00,000  
- Annual Interest Rate: 10%  
- Loan Tenure: 5 years  

**Results:**  
- Monthly EMI = 2124.70  
- Total Payment = 1,27,482.00  
- Total Interest = 27,482.00  

---

## How It Works

1. Prompts the user for:  
   - Loan amount (P)  
   - Annual interest rate (%)  
   - Tenure (in years)  
2. Converts the annual rate into a monthly rate.  
3. Applies the EMI formula.  
4. Calculates:  
   - Monthly EMI  
   - Total Payment (Principal + Interest)  
   - Total Interest payable  
5. Prints all results clearly.  

---

## How to Run

Save the file as `emi_calculator.py` and run it:

```bash
python emi_calculator.py
