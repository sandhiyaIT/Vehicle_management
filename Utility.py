def choice_template(c1,c2,c3):
    while True:
        print(f"1. {c1}")
        print(f"2. {c2}")
        print(f"3. {c3}")
        user_choice = input("enter your choice : ")
        match user_choice:
            case "1":
                return 1
            case "2":
                return 2
            case "3":
                break
            case _ :
                print("Please enter either 1, 2 or 3")
                continue
        break
