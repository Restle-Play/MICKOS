import calc
import os
while True :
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
