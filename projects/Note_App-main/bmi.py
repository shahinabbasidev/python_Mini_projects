# getting user inputs as height and weight
def get_user_input():
    weight = float(input("Enter your weight (kg) : "))
    height = float(input("Enter your height (m) : "))
    return weight,height

# calculate bmi
def calclate_bmi(weight,height):
    return weight // (height**2)


# get the bmi result
def get_bmi_result(bmi):
    if bmi < 18.5:
        print("Under")
    elif 18.5 <= bmi < 25:
        print("Normal")
    elif 25 <= bmi < 30:
        print("Overweight")
    elif 30 <= bmi < 35:
        print("Obese")
    else:
        print("Extremely Obese")


#main function
def main():
    weight,height = get_user_input()
    bmi = calclate_bmi(weight,height)
    get_bmi_result(bmi)

if __name__ == "__main__":
    main()

