def calculating_bmi(weight, height):
    bmi = weight / (height * 2)
    return bmi


def status_bmi(bmi):
    if bmi < 18:
        return "underweight"
    if bmi < 25:
        return "normal"
    if bmi < 30:
        return "fat"
    else:
        return "fat as fuck"


print(" calculate your weight")
weight = float(input("enter your weight"))
height = float(input("enter your height"))

bmi = calculating_bmi(weight, height)
status = status_bmi(bmi)

print(f"your bmi is : {bmi: .2f}")
print(f"status is : {status}")
