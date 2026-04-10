
num_people = int(input("how many people want to caculate BMl?"))


#loop through each person
for d in range(num_people):
    print(f"\nperson {d + 1}")

    weight = float(input("enter weight (kg):"))
    height = float(input("enter height (m):"))

    bmi = weight / (height **2)
    print("your BMl is:,round(bmi, 3)")

    # optional: BMl categories
    if bmi<18.5: 
        print("category:underweight")
    elif bmi< 25:
        print("categories:nomal weight")
    elif bmi< 30:
        print("category:over weight")
    else:
        print("category:obese")