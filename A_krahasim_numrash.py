try:
    n = int(input("Vendosni një numër të plotë: "))

    if n > 0:
        result = "Pozitiv"
    elif n == 0:
        result = "Zero"
    else:
        result = "Negativ"

    if n % 5 == 0 and n != 0:
        result += " (Sh.m i 5)"

    print(result)

except ValueError:
    print("Inputi duhet të jetë një numër i plotë.")
    