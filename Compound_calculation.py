Principal = float(input("Enter Principal amount: "))
Rate = float(input("Enter Rate of Interest (%): "))
Time = float(input("Enter Time (years): "))

Compound_Amount = Principal * (1 + Rate/100) ** Time

Compound_Interest = Compound_Amount - Principal

print("\n--- Result ---")
print("Compound_Amount:Rs.",Compound_Amount)
print("Compound_Interest:Rs.", Compound_Interest)
