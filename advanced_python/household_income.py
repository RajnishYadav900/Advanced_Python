# One-dimensional array of household incomes
incomes = [25000, 30000, 28000, 32000, 27000]

# Calculate total and average 
total = sum(incomes)
print(f"total income is:",total)
average = total / len(incomes)

print("Average Household Income:", average)

# Calculate deviation from average
print("Income Deviation from Average:")
for income in incomes:
    deviation = income - average
    print(f"Income is: {income}, Deviation is: {deviation}")
