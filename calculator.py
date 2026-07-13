dollar = input("what was your bill? ").strip("$")
percentage = float(input("How much do you want to tip? ").strip("%"))/100
tip = float(dollar) * percentage
print(f"Your tip is ${tip:.2f}")