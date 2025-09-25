print("--- Menu ---")
print("Keni këto komanda: info, ndihme, dalje")

while True:
    komanda = input("Shkruani komandën tuaj: ").lower() 
    match komanda:
        case "info":
            print("Ky është një program shembull me match-case.")
        case "ndihme":
            print("Ju mund të përdorni komandat 'info', 'ndihme', ose 'dalje'.")
        case "dalje":
            print("Mirupafshim!")
            break 
        case _:
            print("Komandë e panjohur. Ju lutem provoni përsëri.")
    print("-" * 20)



print("\n--- Kalendari ---")
try:
    dita = int(input("Vendosni një numër nga 1 deri në 7: "))

    match dita:
        case 1:
            print("E Hënë")
        case 2:
            print("E Martë")
        case 3:
            print("E Mërkurë")
        case 4:
            print("E Enjte")
        case 5:
            print("E Premte")
        case 6:
            print("E Shtunë")
        case 7:
            print("E Diel")
        case _:
            print("Gabim: Numri duhet të jetë ndërmjet 1 dhe 7.")

except ValueError:
    print("Gabim: Ju lutem vendosni një numër të plotë.")