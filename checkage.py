def check_age():
    name = input(" your name")

    try:
        age = int(input(" enter your age"))
        print(f"hello {name} ")
        if age < 18:
            print("your not eligible")
        elif age >= 18:
            print("your are eligible")
    except:
        print("invalid Please enter number in age column")


check_age()
