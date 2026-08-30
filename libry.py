print("=" * 40)
print("sakhte profile")
print("=" * 40)
print()
name = input("name khod ra wared konid:")
family = input("famil khod ra wared konid:")
age = int(input("sen khod ra wared konid:"))
ghad_cm = float(input("ghad khod ra wared kpnid:"))
vazn_kg = float(input("vazn khod ra wared konid:"))
print()
print("-" * 40)
print("ettelaat shoma sabt shod!")
print("-" * 40)
print()
full_name = name + " " + family
ghad_m = ghad_cm / 100
bmi = vazn_kg / (ghad_m * ghad_m)
print(f"name kamel:  {full_name}")
print(f"sen: {age} sal")
print(f"ghad: {ghad_cm} santimetr")
print(f"vazn: {vazn_kg} kilo-gram")
print(f"BMI: {bmi:.1f}")
if bmi < 18.5:
    status = "kam-bode vazn"
elif 18.5 <= bmi < 25:
    status = "vazne normal"
elif 25 <= bmi < 30:
    status = "ezafe vazn"
else:
    status = "chaghi"
print(f"vaziat: {status}")
if age <18:
    print("!tavajoh!: shoma zire 18 sal hastid")
elif age >= 65:
    print("!tavajoh!: shoma bala-ye 65 sal hastid")   
print()
print("=" * 40)
print("az inke az barname ma estefade kardid moteshakerim!")
print("=" * 40)