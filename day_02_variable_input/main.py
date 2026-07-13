print("Welcome to the tip calculator!")
bill=float(input("What was the total bill?  $ "))
tip=float(input("How much % would you like to give 10 ,12 or 15 ?"))
people_count=int(input("How many people to split the bill?"))
final_tip=(bill * (1+ tip/100)) / 5
final_tips=round(final_tip , 2)

print(f"Each person should pay: {final_tips}")
