# main.py - the menu that connects all files
from config import MENU
from database import connect
from actions import add_flow, report_flow

def main():
    conn = connect()
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            add_flow(conn)
        elif choice == "2":
            report_flow(conn)
        elif choice == "3":
            break
        else:
            print("Please choose 1, 2 or 3.")
    conn.close()
    print("Goodbye!")

if __name__ == "__main__":
    main()
