#momo project
from random import choice
from unittest import case

#MoMo User
def momouser():
            number1 = input("Enter Number To Transfer Money: ")
            number2 = input("Confirm Number To Transfer Money: ")
            while number1 != number2:
                print("Number does not match. Please try again!")
                number1 = input("Enter Number To Transfer Money: ")
                number2 = input("Confirm Number To Transfer Money: ")
            else: amount = input("Enter Amount To Transfer: ")
            ref = input("Input Reference: ")
            pin = int(input("Enter Your MoMo Pin: "))
            print("Confirm Transaction")
            print("1) Yes")
            print("2) No")
            confirmation = input("Enter your choice: ")
            if confirmation == "1":
                print("GHS" + amount, "with reference", ref, "has been transferred to", number1, "Succsessfully. Thanks For Using MTN MoMo.")
            else:
                print("Transaction has been cancelled.")

#Non Momo User
def nonmomouser():
            number1 = input("Enter Number To Transfer Money: ")
            number2 = input("Confirm Number To Transfer Money: ")
            while number1 != number2:
                print("Number does not match. Please try again!")
                number1 = input("Enter Number To Transfer Money: ")
                number2 = input("Confirm Number To Transfer Money: ")
            else:
                amount = input("Enter Amount To Transfer: ")
            ref = input("Input Reference: ")
            pin = int(input("Enter Your MoMo Pin: "))
            print("Confirm Transaction")
            print("1) Yes")
            print("2) No")
            confirmation = input("Enter your choice: ")
            if confirmation == "1":
                print("GHS" + amount, "with reference", ref, "has been transferred to", number1,
                      "Succsessfully. Thanks For Using MTN MoMo.")
            else:
                print("Transaction has been cancelled.")

#Send with Care
def care():
            print("Service temporarily unavailable")

#Other Networks
def onets():
            print("Select Network")
            print("1) Telecel")
            print("2) AT")
            print("3) Glo")
            choice = input("Enter your choice: ")

            match choice:

#Telecel

                case "1":
                    number1 = input("Enter Number To Transfer Money: ")
                    number2 = input("Confirm Number To Transfer Money: ")
                    while number1 != number2:
                        print("Number does not match. Please try again!")
                        number1 = input("Enter Number To Transfer Money: ")
                        number2 = input("Confirm Number To Transfer Money: ")
                    else:
                        amount = input("Enter Amount To Transfer: ")
                    ref = input("Input Reference: ")
                    pin = int(input("Enter Your MoMo Pin: "))
                    print("Confirm Transaction")
                    print("1) Yes")
                    print("2) No")
                    confirmation = input("Enter your choice: ")
                    if confirmation == "1":
                        print("GHS" + amount, "with reference", ref, "has been transferred to Telecel number", number1,
                              "Succsessfully. Thanks For Using MTN MoMo.")
                    else:
                        print("Transaction has been cancelled.")

#AT

                case "2":
                    number1 = input("Enter Number To Transfer Money: ")
                    number2 = input("Confirm Number To Transfer Money: ")
                    while number1 != number2:
                        print("Number does not match. Please try again!")
                        number1 = input("Enter Number To Transfer Money: ")
                        number2 = input("Confirm Number To Transfer Money: ")
                    else:
                        amount = input("Enter Amount To Transfer: ")
                    ref = input("Input Reference: ")
                    pin = int(input("Enter Your MoMo Pin: "))
                    print("Confirm Transaction")
                    print("1) Yes")
                    print("2) No")
                    confirmation = input("Enter your choice: ")
                    if confirmation == "1":
                        print("GHS" + amount, "with reference", ref, "has been transferred to AT number", number1,
                              "Succsessfully. Thanks For Using MTN MoMo.")
                    else:
                        print("Transaction has been cancelled.")

#Glo

                case "3":
                    number1 = input("Enter Number To Transfer Money: ")
                    number2 = input("Confirm Number To Transfer Money: ")
                    while number1 != number2:
                        print("Number does not match. Please try again!")
                        number1 = input("Enter Number To Transfer Money: ")
                        number2 = input("Confirm Number To Transfer Money: ")
                    else:
                        amount = input("Enter Amount To Transfer: ")
                    ref = input("Input Reference: ")
                    pin = int(input("Enter Your MoMo Pin: "))
                    print("Confirm Transaction")
                    print("1) Yes")
                    print("2) No")
                    confirmation = input("Enter your choice: ")
                    if confirmation == "1":
                        print("GHS" + amount, "with reference", ref, "has been transferred to Telecel number", number1,
                              "Succsessfully. Thanks For Using MTN MoMo.")
                    else:
                        print("Transaction has been cancelled.")

                case _: print("Invalid Option. Try again!")

#Bank Transfer
def bank():
            print("Banks Transfer Service")
            print("1) Wallet to Bank Account")
            print("2) Bank Account to your Wallet")
            choice = input("Enter your choice: ")

            if choice == "1":
                print("Select Your Bank Account")
                print("Please Select the Bank")
                print("1) STANCHART")
                print("2) ABSA")
                print("3) GCB")
                print("4) FIDELITY")
                print("5) ADB")
                print("6) UMB")
                print("7) REPUBLIC")
                print("8) ZENITH")
                print("9) ECOBANK")

            else:
                print("Select Your Bank Account")
                print("Please Select the Bank")
                print("1) STANCHART")
                print("2) ABSA")
                print("3) GCB")
                print("4) FIDELITY")
                print("5) ADB")
                print("6) UMB")
                print("7) REPUBLIC")
                print("8) ZENITH")
                print("9) ECOBANK")

#option1 transfer money
def transfermoney():
                print("1) MoMo User")
                print("2) Non MoMo User")
                print("3) Send with Care")
                print("4) Other Networks")
                print("5) Bank Account")
                print("# for next")
                choice = input("Enter Your Choice: ")

                match choice:
                    case "1":
                        momouser()

                    case "2":
                        nonmomouser()

                    case "3":
                        care()

                    case "4":
                        onets()

                    case "5":
                        bank()

                    case _:
                        print("Invalid Option. Try again!")

def momopay():
    print("Don't miss out! More offers on the MoMo App")
    print("1) MoMoPay")
    print("2) Pay")
    print("# for next")
    choice = input("Enter your choice: ")
    match choice:
        case "1":
            number1 = input("Enter Merchant ID/Payment Reference: ")
            number2 = input("Confirm Merchant ID/Payment Reference: ")
            while number1 != number2:
                print("ID does not match. Please try again!")
                number1 = input("Enter Merchant ID/Payment Reference: ")
                number2 = input("Confirm Merchant ID/Payment Reference: ")
            else:
                amount = input("Enter Amount To Transfer: ")
            ref = input("Input Reference: ")
            pin = int(input("Enter Your MoMo Pin: "))
            print("Confirm Transaction")
            print("1) Yes")
            print("2) No")
            confirmation = input("Enter your choice: ")
            if confirmation == "1":
                print("GHS" + amount, "with reference", ref, "has been transferred to", number1,
                      "Succsessfully. Thanks For Using MTN MoMo.")
            else:
                print("Transaction has been cancelled.")

        case "2":
            print("Pay Bill")
            print("1) Utilities")
            print("2) TV&Entertainment")
            print("3) School Fees")
            print("4) MTN Bills")
            print("5) General Payment")
            print("6) EVD")
            print("0) Back")
            print("# for next")
            choice = input("Enter your choice: ")

        case _:
            print("Invalid Option. Try again!")

def airtime():
            print("Enjoy exclusive 100% bonus airtime only onthe MoMo App")
            print("1) Airtime")
            print("2) Internet Bundles")
            print("3) Fixed Broadband")
            print("4) Schedule Airtime")
            print("0) Back")
            choice = input("Enter your choice: ")

            match choice:
                case "1":
                    print("Airtime")
                    print("1) Self")
                    print("2) Others")
                    print("3) Welcome Pack")
                    print("4) Other Networks")
                    print("0) Back")
                    choice = input("Enter your choice: ")
                    match choice:
                        case "1":
                            amount = input("Enter Amount To Purchase: ")
                            pin = int(input("Enter Your MoMo Pin: "))
                            print("Confirm Transaction")
                            print("1) Yes")
                            print("2) No")
                            confirmation = input("Enter your choice: ")
                            if confirmation == "1":
                                print("Airtime amount of GHS" + amount,
                                      "has been purchased Succsessfully. Thanks For Using MTN MoMo.")
                            else:
                                print("Transaction has been cancelled.")

                        case "2":
                            number1 = input("Enter Recepient Number: ")
                            number2 = input("Recepient Number: ")
                            while number1 != number2:
                                print("Number does not match. Please try again!")
                                number1 = input("Enter Recepient Number: ")
                                number2 = input("Confirm Recepient Number: ")
                            else:
                                amount = input("Enter Amount To Purchase: ")
                            pin = int(input("Enter Your MoMo Pin: "))
                            print("Confirm Transaction")
                            print("1) Yes")
                            print("2) No")
                            confirmation = input("Enter your choice: ")
                            if confirmation == "1":
                                print("Airtime amount of GHS" + amount, "has been purchased for", number1,
                                      "Succsessfully. Thanks For Using MTN MoMo.")
                            else:
                                print("Transaction has been cancelled.")

                        case "3":
                            print ("Welcome to MTN")

                        case "4":
                            print("Select Network")
                            print("1) Telecel")
                            print("2) AT")
                            print("3) Glo")
                            choice = input("Enter your choice: ")
                            match choice:
                                case "1":
                                    number1 = input("Enter Number To Buy Airtime: ")
                                    number2 = input("Confirm Number To Buy Airtime: ")
                                    while number1 != number2:
                                        print("Number does not match. Please try again!")
                                        number1 = input("Enter Number To Buy Airtime: ")
                                        number2 = input("Confirm Number To Buy Airtime: ")
                                    else:
                                        amount = input("Enter Amount To Purchase: ")
                                    pin = int(input("Enter Your MoMo Pin: "))
                                    print("Confirm Transaction")
                                    print("1) Yes")
                                    print("2) No")
                                    confirmation = input("Enter your choice: ")
                                    if confirmation == "1":
                                        print("Airtime amount of GHS" + amount, "has been purchased for Telecel number",
                                              number1,
                                              "Succsessfully. Thanks For Using MTN MoMo.")
                                    else:
                                        print("Transaction has been cancelled.")


                                case "2":
                                    number1 = input("Enter Number To Buy Airtime: ")
                                    number2 = input("Confirm Number To Buy Airtime: ")
                                    while number1 != number2:
                                        print("Number does not match. Please try again!")
                                        number1 = input("Enter Number To Buy Airtime: ")
                                        number2 = input("Confirm Number To Buy Airtime: ")
                                    else:
                                        amount = input("Enter Amount To Purchase: ")
                                    pin = int(input("Enter Your MoMo Pin: "))
                                    print("Confirm Transaction")
                                    print("1) Yes")
                                    print("2) No")
                                    confirmation = input("Enter your choice: ")
                                    if confirmation == "1":
                                        print("Airtime amount of GHS" + amount, "has been purchased for AT number", number1,
                                              "Succsessfully. Thanks For Using MTN MoMo.")
                                    else:
                                        print("Transaction has been cancelled.")

                                case "3":
                                    number1 = input("Enter Number To Buy Airtime: ")
                                    number2 = input("Confirm Number To Buy Airtime: ")
                                    while number1 != number2:
                                        print("Number does not match. Please try again!")
                                        number1 = input("Enter Number To Buy Airtime: ")
                                        number2 = input("Confirm Number To Buy Airtime: ")
                                    else:
                                        amount = input("Enter Amount To Purchase: ")
                                    pin = int(input("Enter Your MoMo Pin: "))
                                    print("Confirm Transaction")
                                    print("1) Yes")
                                    print("2) No")
                                    confirmation = input("Enter your choice: ")
                                    if confirmation == "1":
                                        print("Airtime amount of GHS" + amount, "has been purchased for Glo number",
                                              number1,
                                              "Succsessfully. Thanks For Using MTN MoMo.")
                                    else:
                                        print("Transaction has been cancelled.")

def cashout():
    print("Allow Cash Out")
    print("1) Yes")
    print("2) No")
    choice = input("Enter your choice: ")
    match choice:
        case "1":
            print("Cash Out Allowed")

        case "2":
            print("Proccess Canceled")

        case _:
            print("Invalid Choice. Try again")


def mainmenu():
        print("Unlock more deals, try our new MoMo App")
        print("1) Transfer Money")
        print("2) MoMoPay&Pay Bill")
        print("3) Airtime & Bundles")
        print("4) Allow Cash Out")
        choice = input("Enter your choice: ")
        match choice:
            case "1":
                transfermoney()
            case "2":
                momopay()
            case "3":
                airtime()
            case "4":
                cashout()
            case _:
                print("Invalid Choice. Try again")

mainmenu()