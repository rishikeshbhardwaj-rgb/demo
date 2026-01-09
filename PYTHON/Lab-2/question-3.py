w=float(input("weight in kg ="))
h=float(input("height in meter ="))
BMI=w/h**2
if BMI<18.5:
    print("underweight")
elif BMI>=18.5 and BMI<25:
    print("normal weight")
elif BMI>=25 and BMI<30:
    print("slightly overweight")
else:
    print("clinically obese")