from scanner import *
import os

def login():
    return input("Password: ") == "1234"

def menu():
    print("""
==== MAROOF TOOLKIT ====
1. Port Scan
2. Web Scan
3. Subdomain Scan
4. Username OSINT
5. Smart Scan ⭐
6. Launch GUI
7. Exit
""")

def main():
    if not login():
        print("Access Denied")
        return

    while True:
        menu()
        ch = input("Select: ")

        if ch == "1":
            print(port_scan(input("Target IP: ")))
        elif ch == "2":
            print(web_scan(input("URL: ")))
        elif ch == "3":
            print(subdomain_scan(input("Domain: ")))
        elif ch == "4":
            print(username_check(input("Username: ")))
        elif ch == "5":
            print(smart_scan(input("Target: ")))
        elif ch == "6":
            os.system("python gui.py")
        elif ch == "7":
            break

main()
