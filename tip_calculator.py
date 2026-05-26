# Tip Calculator
# A free sample from "Learn Python Without the Jargon" by LavaBoyyyy.
# All 10 projects solved + 3 full guides: https://itslavaboyyyy.gumroad.com

bill = float(input("Bill amount: $"))
tip_percent = float(input("Tip percent: "))

tip = bill * (tip_percent / 100)
total = bill + tip

print(f"Tip:   ${tip:.2f}")
print(f"Total: ${total:.2f}")
