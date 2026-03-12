def pedir_numero_positivo(mensaje):
    valido = True
    while valido:
        numero = int(input(mensaje))
        if numero > 0:
            valido = False
        else:
            print("Error: no se permiten números negativos. Intenta otra vez.")
    return numero

def validar_empty_string(mensaje):
    valido = True
    while valido:
        string = input(mensaje).strip()
        if string:
            valido = False
        else:
            print("Error: no se permiten cadenas vacías. Intenta otra vez.")
    return string

def shopping_sytems ():
    print("-------------------------------")
    print("Welcome to the shopping system!")
    print("-------------------------------")


    history = []
    continue_program = True

    while continue_program:
         
        try:

            product = validar_empty_string("Product: ")
            quantity = pedir_numero_positivo("Quantity: ")
            price = pedir_numero_positivo("Price: ")

            total = quantity * price

            purchase = {
                "product": product,
                "quantity": quantity,
                "price": price,
                "total": total
            }

            history.append(purchase)
            validate = True
            while validate:
                answer = input("Do you want to add another product? (yes or no): ").lower().strip()
                if answer not in ["yes", "no"]:
                    print("Invalid option. Please enter 'yes' or 'no'.")
                else:
                    validate = False
            
            if answer == "yes":
                continue_program = True

            else:
                print("Plese write yes or no in minnuscules to continue")
                continue_program = False

                print
                print("\nPurchase history:")
                print("-------------------")

                total_sum = 0

                for purchase in history:
                    print("- Product:", purchase["product"])
                    print("- Quantity:", purchase["quantity"])
                    print("- Price:", purchase["price"])
                    print("- Total:", purchase["total"])
                    print("------------------")
                    print("Thank you for your use of the shopping system, have a nice day!   ")

                    total_sum += purchase["total"]

                print("Total of all purchases:", total_sum)

        except ValueError:
             print("Invalid option. Please enter a valid number for quantity and price.")
             
    
    
    
shopping_sytems ()



    