try:
    cmimi = float(input("Vendosni çmimin: "))

    if cmimi < 100:
        print("I lirë")
    elif cmimi >= 100 and cmimi < 500:
        print("Mesatar")
    else: 
        print("I shtrenjtë")

except ValueError:
    print("Inputi duhet të jetë një numër.")
