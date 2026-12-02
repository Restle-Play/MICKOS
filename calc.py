def calc() :
    import os
    operation = {
    "add" : "+",
    "sub" : "-",
    "mul" : "*",
    "div" : "/",
    }
    while True :
        command = input("Mickouser $-: ").lower()
        tokens = command.split()
        
        if not tokens :
            continue
        if command == "--help":
            print("""ADD : ADDITION
        SUB : SUBTRACTOR
        MUL : MULTIPLICATION
        DIV  DIVISION
        exit : Exit the program
        clear : Clear the page""")
        elif command == "clear" :
            os.system("clear")
        elif len(tokens) == 3 :
            try:
                a = operation[tokens[0]]
                b = int(tokens[1])
                c = int(tokens[2])

                if a == "+" :
                    print("hasil : ",b + c)
                elif a == "-" :
                    print("hasil : ",b - c)
                elif a == "*" :
                    print("hasil : ",b * c)
                elif a == "/" :
                    print("hasil : ",b / c)
            except KeyboardInterrupt :
                print("Keyboard Terganggu")
            except KeyError :
                print("Unknown command")
            except ZeroDivisionError :
                print("Tidak bisa dibagi 0")     
            except ValueError :
                print("Harus Angka")
            except ValueError :
                print("Argumen kurang")
        elif command == "exit" :
            print("Back to the main")
            break
