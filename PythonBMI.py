weight = float(input('Enter your weight in kg: '))
height = float(input('Enter your height in metres: '))
BMI = weight / height**2

if BMI <= 18.5 :
    print(f' your BMI is :{BMI:.2f} and you are underweight')
elif  BMI > 18.5 and BMI <= 24.9 :
    print(f"your BMI is : {BMI:.2f} and your weight is normal")
elif BMI > 24.9 and BMI <= 29.9 :
    print(f"your BMI is : {BMI:.2f} and you are overweight")
elif BMI >= 30 :
    print(f"your BMI is : {BMI:.2f} and you are obese")




