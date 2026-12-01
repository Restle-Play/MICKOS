def calc() :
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
        DIV  DIVISION""")
        elif len(tokens) == 3 :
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
            
        elif command == "exit" :
            print("Back to the main")
            break