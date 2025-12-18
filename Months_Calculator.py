#monthly_salary=9,600000frw
#monthly_deposit_on_account=15% of monthly_salary
#compound_interest_rate_permonth=6%/12
#loan_amaount=80000000frw
#required_savings=25% of loan_amaount
#Write a python program that determines how many monts will it take
#to get the needed 25% on your saving account
# Constants based on your requirements
monthly_salary = 9600000
monthly_deposit_rate = 0.15
annual_interest_rate = 0.06
loan_amount = 80000000
required_savings_rate = 0.25

# Calculated variables
monthly_deposit = monthly_salary * monthly_deposit_rate
monthly_interest_rate = annual_interest_rate / 12
target_savings = loan_amount * required_savings_rate

# Simulation variables
current_savings = 0
months = 0

# Calculation loop
while current_savings < target_savings:
    months += 1
    # Add the monthly deposit
    current_savings += monthly_deposit
    # Apply monthly compound interest to the new balance
    current_savings += current_savings * monthly_interest_rate

print(f"Target Savings Needed: {target_savings:,.0f} FRW")
print(f"Monthly Deposit: {monthly_deposit:,.0f} FRW")
print(f"It will take {months} months to reach the goal.")
print(f"Final Savings Balance: {current_savings:,.2f} FRW")
