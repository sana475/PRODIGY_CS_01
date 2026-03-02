

def encrypt(plaintext: str, shift: int) -> str:

    ciphertext = ""
    shift = shift % 26  # normalize
    for char in plaintext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            ciphertext += chr((ord(char) - base + shift) % 26 + base)
        else:
            ciphertext += char   # spaces/symbols stay as-is
    return ciphertext


def decrypt(ciphertext: str, shift: int) -> str:

    return encrypt(ciphertext, -shift)


def brute_force(ciphertext: str) -> None:

    print("\n" + "-" * 54)
    print("   BRUTE FORCE - All 25 Possible Decryptions")
    print("-" * 54)
    for shift in range(1, 26):
        print(f"  Shift {shift:>2}  :  {decrypt(ciphertext, shift)}")
    print("-" * 54)


def get_shift() -> int:

    while True:
        try:
            shift = int(input("  Shift value (1-25)  : "))
            if 1 <= shift <= 25:
                return shift
            print("  [!] Must be between 1 and 25. Try again.\n")
        except ValueError:
            print("  [!] Numbers only. Try again.\n")


def get_choice(valid: list) -> str:

    while True:
        c = input("\n  Your choice         : ").strip()
        if c in valid:
            return c
        print(f"  [!] Enter one of: {valid}")


def banner() -> None:
    print("\n" + "=" * 54)
    print("    CAESAR CIPHER  |  Encrypt & Decrypt Tool")
    print("    Prodigy InfoTech Cybersecurity Internship")
    print("=" * 54)


def show_result(label: str, original: str, output: str, shift: int) -> None:
    print("\n" + "-" * 54)
    print(f"  Input       :  {original}")
    print(f"  Shift Used  :  {shift}")
    print(f"  {label:<12}:  {output}")
    print("-" * 54)


def menu() -> None:
    print("\n  +-------------------------------+")
    print("  |          MAIN MENU            |")
    print("  +-------------------------------+")
    print("  |  1.  Encrypt a message        |")
    print("  |  2.  Decrypt a message        |")
    print("  |  3.  Brute Force Attack       |")
    print("  |  4.  Exit                     |")
    print("  +-------------------------------+")


def main() -> None:
    banner()
    while True:
        menu()
        choice = get_choice(['1', '2', '3', '4'])

        if choice == '1':
            print("\n  --- ENCRYPT ---")
            msg = input("  Enter message       : ")
            shift = get_shift()
            show_result("Encrypted", msg, encrypt(msg, shift), shift)

        elif choice == '2':
            print("\n  --- DECRYPT ---")
            msg = input("  Enter cipher text   : ")
            shift = get_shift()
            show_result("Decrypted", msg, decrypt(msg, shift), shift)

        elif choice == '3':
            print("\n  --- BRUTE FORCE ---")
            msg = input("  Enter cipher text   : ")
            brute_force(msg)

        elif choice == '4':
            print("\n  Goodbye! Keep learning Cybersecurity!\n")
            break

        cont = input("\n  Back to menu? (y/n) : ").strip().lower()
        if cont != 'y':
            print("\n  Goodbye!\n")
            break


if __name__ == "__main__":
    main()
