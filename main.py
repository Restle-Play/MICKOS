import calc
import os
while True :
    try:
        command = input("Mickouser $-: ")
        if command == "--help" :
            print("""calc : calculator
            clear : clear all
            exit : exit the programs""")
        elif command == "calc" :
            print("Opening Calculator")
            calc.calc()
        elif command == "clear" :
            os.system("clear")
        elif command == "exit" :
            break
    except KeyboardInterrupt :
        print("Keyboard Terganggu atau Dihentikan Oleh user")
    except KeyError :
        print("Unknown command")
    except ZeroDivisionError :
        print("Tidak bisa dibagi 0")     
    except ValueError :
        print("Argumen kurang atau harus angka")